
from datetime import datetime, timedelta, timezone
import uuid
from pydantic import BaseModel, Field
from pathlib import Path
import pandas as pd
from fastapi import FastAPI, HTTPException
from backend.database import (
    initialize_database,
    save_order,
    get_all_orders,
    update_saved_order_status,
    save_customer,
    get_customer
)

app = FastAPI(title="Twiggy Genie Commerce API")
initialize_database()

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

restaurants = pd.read_csv(DATA_DIR / "restaurants.csv")
dishes = pd.read_csv(DATA_DIR / "dishes.csv")

restaurants["is_open"] = (
    restaurants["is_open"].astype(str).str.lower()
    .isin(["true", "1", "yes"])
)

def records(df):
    return (
        df.astype(object)
        .where(pd.notna(df), None)
        .to_dict(orient="records")
    )


@app.get("/")
def home():
    return {"message": "Welcome to Twiggy Genie API!"}


@app.get("/health")
def health():
    return {
        "status": "running",
        "restaurants": len(restaurants),
        "dishes": len(dishes)
    }


@app.get("/restaurants")
def search_restaurants(city: str, cuisine: str = None):
    result = restaurants[
        (restaurants["city"].str.lower() == city.lower()) &
        (restaurants["is_open"])
    ]

    if cuisine:
        result = result[
            result["cuisine"].str.contains(
                cuisine, case=False, na=False
            )
        ]

    return records(result)


@app.get("/restaurants/{restaurant_id}/menu")
def get_menu(
    restaurant_id: str,
    diet: str = None,
    max_price: float = None
):
    restaurant = restaurants[
        restaurants["id"] == restaurant_id
    ]

    if restaurant.empty:
        raise HTTPException(404, "Restaurant not found")

    result = dishes[
        dishes["restaurant_id"] == restaurant_id
    ]

    if diet == "veg":
        result = result[result["veg_type"] == "veg"]

    elif diet == "nonveg":
        result = result[result["veg_type"] == "nonveg"]

    elif diet == "eggetarian":
        result = result[
            result["veg_type"].isin(["veg", "egg"])
        ]

    elif diet == "jain":
        result = result[
            result["jain_friendly"].astype(str).str.lower()
            .isin(["true", "1", "yes"])
        ]

    if max_price is not None:
        result = result[result["price"] <= max_price]

    return records(result)

# Temporary cart for testing
cart = []

class CartItem(BaseModel):
    dish_id: str
    quantity: int = Field(default=1, ge=1, le=20)


@app.post("/cart/add")
def add_to_cart(item: CartItem):

    dish = dishes[dishes["id"] == item.dish_id]

    if dish.empty:
        raise HTTPException(404, "Dish not found")

    dish = dish.iloc[0]

    restaurant = restaurants[
        restaurants["id"] == dish["restaurant_id"]
    ]

    if restaurant.empty or not restaurant.iloc[0]["is_open"]:
        raise HTTPException(400, "Restaurant is closed")

    existing = next(
        (x for x in cart if x["dish_id"] == item.dish_id),
        None
    )

    if existing:
        existing["quantity"] += item.quantity
    else:
        cart.append({
            "dish_id": item.dish_id,
            "name": dish["name"],
            "price": float(dish["price"]),
            "quantity": item.quantity
        })

    return {"message": "Item added to cart", "cart": cart}


@app.get("/cart")
def view_cart():

    total = sum(
        item["price"] * item["quantity"]
        for item in cart
    )

    return {
        "items": cart,
        "total_items": sum(x["quantity"] for x in cart),
        "total_price": round(total, 2)
    }


@app.delete("/cart/remove/{dish_id}")
def remove_from_cart(dish_id: str):

    global cart

    cart = [
        item for item in cart
        if item["dish_id"] != dish_id
    ]

    return {"message": "Item removed", "cart": cart}

# Order confirmation storage
confirmations = {}
orders = []

class CustomerRegistration(BaseModel):
    name: str
    mobile: str
    
class OrderConfirmation(BaseModel):
    confirmation_id: str


@app.post("/order/preview")
def preview_order(customer_mobile: str = ""):

    if not cart:
        raise HTTPException(400, "Your cart is empty")

    total = sum(
        item["price"] * item["quantity"]
        for item in cart
    )

    confirmation_id = str(uuid.uuid4())

    confirmations[confirmation_id] = {
    "items": [item.copy() for item in cart],
    "total": total,
    "customer_mobile": customer_mobile,
    "expires_at": datetime.now(timezone.utc)
    + timedelta(minutes=5)
}

    return {
        "message": "Please review and confirm your order",
        "confirmation_id": confirmation_id,
        "items": confirmations[confirmation_id]["items"],
        "total_price": total,
        "expires_in_minutes": 5
    }



@app.post("/customers/register")
def register_customer(data: CustomerRegistration):

    existing_customer = get_customer(data.mobile)

    if existing_customer:
        raise HTTPException(
            400, "Customer already registered. Please login."
        )

    save_customer(data.name, data.mobile)

    return {
        "message": "Registration successful!",
        "customer": {
            "name": data.name,
            "mobile": data.mobile
        }
    }


@app.get("/customers/login")
def login_customer(mobile: str):

    customer = get_customer(mobile)

    if not customer:
        raise HTTPException(
            404, "Customer not found. Please register first."
        )

    return {
        "message": "Login successful!",
        "customer": customer
    }

@app.post("/order/place")
def place_order(data: OrderConfirmation):

    confirmation = confirmations.get(data.confirmation_id)

    if not confirmation:
        raise HTTPException(
            400, "Invalid or already used confirmation ID"
        )

    if datetime.now(timezone.utc) > confirmation["expires_at"]:
        del confirmations[data.confirmation_id]
        raise HTTPException(400, "Confirmation ID expired")

    order = {
        "order_id": "ORD-" + uuid.uuid4().hex[:8].upper(),
        "status": "PLACED",
        "items": confirmation["items"],
        "total_price": confirmation["total"],
        "customer_mobile": confirmation.get("customer_mobile", "")
    }

    orders.append(order)

    # Save the order permanently in SQLite
    save_order(order)

    del confirmations[data.confirmation_id]
    cart.clear()

    return {
        "message": "Order placed successfully",
        "order": order
    }


@app.get("/orders")
def view_orders():
    return get_all_orders()


@app.get("/orders/{order_id}")
def track_order(order_id: str):

    saved_orders = get_all_orders()

    order = next(
        (o for o in saved_orders if o["order_id"] == order_id),
        None
    )

    if not order:
        raise HTTPException(404, "Order not found")

    return order


@app.patch("/orders/{order_id}/status")
def update_order_status(order_id: str, status: str):

    allowed_statuses = [
        "PLACED",
        "PREPARING",
        "OUT_FOR_DELIVERY",
        "DELIVERED"
    ]

    if status not in allowed_statuses:
        raise HTTPException(400, "Invalid order status")

    saved_orders = get_all_orders()

    order = next(
        (o for o in saved_orders if o["order_id"] == order_id),
        None
    )

    if not order:
        raise HTTPException(404, "Order not found")

    update_saved_order_status(order_id, status)

    order["status"] = status

    return {
        "message": "Order status updated",
        "order": order
    }
