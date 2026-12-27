
import streamlit as st
import requests

import os
API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="Twiggy Genie | Food Ordering",
    page_icon="🍔",
    layout="wide"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
.stApp {
    background: #fffaf3;
}
header {visibility: hidden;}

.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}

.hero {
    background: linear-gradient(120deg, #ff6b35, #ff9f1c);
    padding: 35px;
    border-radius: 22px;
    color: white;
    margin-bottom: 25px;
}

.hero h1 {
    color: white;
    font-size: 42px;
    font-weight: 800;
}

.hero p {
    color: white;
    font-size: 17px;
}

.section-title {
    color: #292524;
    font-size: 26px;
    font-weight: 800;
    margin-top: 20px;
}

.food-card {
    background: white;
    padding: 20px;
    border-radius: 16px;
    border: 1px solid #f0e5d8;
    margin-bottom: 12px;
}

.food-card h3 {
    color: #292524;
}

.food-card p {
    color: #78716c;
}

.stButton > button {
    background: #ff6b35;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    padding: 10px 20px;
}

.stButton > button:hover {
    background: #e85b25;
    color: white;
    border: none;
}

[data-testid="stMetric"] {
    background: white;
    padding: 18px;
    border-radius: 15px;
    border: 1px solid #f0e5d8;
}
</style>
""", unsafe_allow_html=True)

# ---------- HEADER ----------
st.markdown("""
<div class="hero">
    <h1>🍔 Twiggy Genie</h1>
    <p>Your cravings, our command. Discover delicious food and order with ease!</p>
    <b>Fresh food • Great restaurants • Happy moments</b>
</div>
""", unsafe_allow_html=True)

# ---------- NAVIGATION ---------

pages = [
    "👤 Customer Login",
    "🏠 Home",
    "🍽️ Restaurants & Menu",
    "🛒 My Cart",
    "💳 Checkout",
    "📦 Track Order",
    "⚙️ Admin Panel"
]

if "selected_page" not in st.session_state:
    st.session_state["selected_page"] = "🏠 Home"

if st.session_state.get("go_to_checkout", False):
    st.session_state["selected_page"] = "💳 Checkout"
    st.session_state["go_to_checkout"] = False

page = st.radio(
    "Navigation",
    pages,
    horizontal=True,
    label_visibility="collapsed",
    key="selected_page"
)


st.markdown("---")

# ---------- CUSTOMER LOGIN ----------

if page == "👤 Customer Login":

    st.markdown("## 👤 Customer Account")
    st.write("Login or create your Twiggy Genie account.")

    if "customer" in st.session_state:

        customer = st.session_state["customer"]

        st.success(f"Welcome, {customer['name']}! 🎉")
        st.write("Mobile:", customer["mobile"])

        if st.button("Logout"):
            del st.session_state["customer"]
            st.rerun()

    else:

        login_tab, register_tab = st.tabs(
            ["Login", "Register"]
        )

        with login_tab:

            mobile = st.text_input(
                "Mobile Number",
                key="login_mobile"
            )

            if st.button("Login", key="customer_login"):

                if len(mobile) != 10 or not mobile.isdigit():
                    st.warning("Enter a valid 10-digit mobile number.")

                else:
                    try:
                        response = requests.get(
                            f"{API_URL}/customers/login",
                            params={"mobile": mobile},
                            timeout=10
                        )

                        response.raise_for_status()

                        customer = response.json()["customer"]

                        st.session_state["customer"] = customer
                        st.success("Login successful!")
                        st.rerun()

                    except requests.RequestException:
                        st.error(
                            "Login failed. Please register first "
                            "or check your mobile number."
                        )

        with register_tab:

            name = st.text_input(
                "Customer Name",
                key="register_name"
            )

            mobile = st.text_input(
                "Mobile Number",
                key="register_mobile"
            )

            if st.button("Create Account"):

                if not name.strip():
                    st.warning("Please enter your name.")

                elif len(mobile) != 10 or not mobile.isdigit():
                    st.warning("Enter a valid 10-digit mobile number.")

                else:
                    try:
                        response = requests.post(
                            f"{API_URL}/customers/register",
                            json={
                                "name": name,
                                "mobile": mobile
                            },
                            timeout=10
                        )

                        response.raise_for_status()

                        customer = response.json()["customer"]

                        st.session_state["customer"] = customer

                        st.success("Account created successfully!")
                        st.rerun()

                    except requests.RequestException:
                        st.error(
                            "Registration failed. This mobile number "
                            "may already be registered."
                        )
# ---------- HOME ----------
if page == "🏠 Home":

    st.markdown(
        '<div class="section-title">Welcome to Twiggy Genie 👋</div>',
        unsafe_allow_html=True
    )

    st.write("Your favourite meals are just a few clicks away.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("🍴 Food choices", "3000+")

    with col2:
        st.metric("🏪 Restaurants", "120+")

    with col3:
        st.metric("📍 Cities", "6")

    st.markdown("---")
    st.subheader("What would you like to do?")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("""
        <div class="food-card">
        <h3>🍕 Explore Restaurants</h3>
        <p>Discover restaurants and explore their delicious menus.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="food-card">
        <h3>🛒 Order Your Food</h3>
        <p>Add your favourite dishes to your cart.</p>
        </div>
        """, unsafe_allow_html=True)

# ---------- RESTAURANTS AND MENU ----------
elif page == "🍽️ Restaurants & Menu":

    st.markdown(
        '<div class="section-title">Discover Restaurants 🍽️</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        city = st.text_input("📍 Your City", "Bengaluru")

    with col2:
        cuisine = st.selectbox(
            "🍜 Choose Cuisine",
            ["All", "South Indian", "North Indian", "Chinese", "Italian"]
        )

    if st.button("🔍 Find Restaurants"):
        try:
            response = requests.get(
                f"{API_URL}/restaurants",
                params={
                    "city": city,
                    "cuisine": "" if cuisine == "All" else cuisine
                },
                timeout=10
            )
            response.raise_for_status()
            restaurants = response.json()

            st.session_state["restaurants"] = restaurants

        except requests.RequestException as e:
            st.error(f"Unable to fetch restaurants: {e}")

    restaurants = st.session_state.get("restaurants", [])

    if restaurants:
        st.markdown("### Available Restaurants")

        for restaurant in restaurants:
            with st.container(border=True):
                col1, col2 = st.columns([4, 1])

                with col1:
                    st.subheader(
                        "🏪 " + str(restaurant.get("name", "Restaurant"))
                    )
                    st.write(
                        f"Cuisine: {restaurant.get('cuisine', 'N/A')}"
                    )
                    st.write(
                        f"⭐ Rating: {restaurant.get('rating', 'N/A')}"
                    )

                with col2:
                    st.write("")
                    st.write(
                        f"ID: {restaurant.get('restaurant_id', 'N/A')}"
                    )

    st.markdown("---")
    st.markdown("### 📖 Explore Menu")

    restaurant_id = st.text_input(
        "Enter Restaurant ID",
        "R001"
    )

    if st.button("View Delicious Menu"):
        try:
            response = requests.get(
                f"{API_URL}/restaurants/{restaurant_id}/menu",
                timeout=10
            )
            response.raise_for_status()
            st.session_state["dishes"] = response.json()

        except requests.RequestException as e:
            st.error(f"Unable to load menu: {e}")

    dishes = st.session_state.get("dishes", [])

    if dishes:
        for dish_index, dish in enumerate(dishes):
            with st.container(border=True):
                col1, col2 = st.columns([4, 1])

                with col1:
                    st.subheader(
                        "🍛 " + str(dish.get("name", "Food"))
                    )
                    st.caption("Freshly prepared and ready to order!")
                    st.markdown(
                        f"**₹{dish.get('price', 'N/A')}**"
                    )

                with col2:
                    st.write("")
                    qty = st.number_input(
                        "Quantity",
                        min_value=1,
                        max_value=10,
                        value=1,
                        key=f"qty_{dish_index}"
                    )

                    if st.button(
                        "Add to Cart",
                        key=f"add_{dish_index}"
                    ):
                        try:
                            result = requests.post(
                            f"{API_URL}/cart/add",
                        json={
                            "dish_id": dish.get("id"),
                            "quantity": qty
                    },
                        timeout=10
                    )
                            result.raise_for_status()
                            st.success("Added to your cart! 🎉")

                        except requests.RequestException as e:
                            st.error(f"Could not add item: {e}")

# ---------- CART ----------


# ---------- CART ----------

elif page == "🛒 My Cart":

    st.markdown(
        '<div class="section-title">Your Shopping Cart 🛒</div>',
        unsafe_allow_html=True
    )

    if st.button("🔄 Refresh Cart"):
        st.session_state["refresh_cart"] = True

    try:
        response = requests.get(
            f"{API_URL}/cart",
            timeout=10
        )
        response.raise_for_status()
        cart = response.json()

        if cart["items"]:
            for item in cart["items"]:
                with st.container(border=True):
                    col1, col2 = st.columns([3, 1])

                    with col1:
                        st.subheader("🍽️ " + item["name"])
                        st.write("Quantity:", item["quantity"])
                        st.write("Price per item: ₹", item["price"])

                    with col2:
                        item_total = item["price"] * item["quantity"]
                        st.markdown(f"### ₹{item_total}")

            st.markdown("---")
            st.subheader("🧾 Bill Summary")
            st.write("Total items:", cart["total_items"])
            st.markdown(f"## Total: ₹{cart['total_price']}")

            if st.button("🛒 Proceed to Checkout"):
                st.session_state["go_to_checkout"] = True
                st.rerun()
                st.session_state["page"] = "Checkout"
                st.rerun()

        else:
            st.info("Your cart is empty. Add some delicious food!")

    except requests.RequestException as e:
        st.error(f"Unable to load cart: {e}")

# ---------- CHECKOUT ----------

elif page == "💳 Checkout":

    st.markdown("## 💳 Checkout")

    if "order_result" in st.session_state:

        order_response = st.session_state["order_result"]
        order = order_response["order"]

        st.success("🎉 Your order has been placed successfully!")
        st.markdown("### 📦 Order Confirmation")

        st.write("Order ID:", order.get("order_id", "N/A"))
        st.write("Status:", order.get("status", "PLACED"))
        st.write("Total Amount: ₹", order.get("total_price", 0))

        st.markdown("### 🍽️ Ordered Items")

        for item in order.get("items", []):
            st.write(
                f"{item['name']} × {item['quantity']} — ₹{item['price'] * item['quantity']}"
            )

        if st.button("Start New Order"):
            del st.session_state["order_result"]
            st.session_state.pop("checkout_preview", None)
            st.rerun()

    else:

        try:
            response = requests.get(
                f"{API_URL}/cart",
                timeout=10
            )
            response.raise_for_status()
            cart = response.json()

            if cart["items"]:

                st.markdown("### 🧾 Your Cart Summary")

                for item in cart["items"]:
                    st.write(
                        f"{item['name']} × {item['quantity']} — ₹{item['price'] * item['quantity']}"
                    )

                st.markdown(
                    f"## Total Amount: ₹{cart['total_price']}"
                )

                st.markdown("### 👤 Delivery Details")

                customer_name = st.text_input("Customer Name")
                mobile = st.text_input("Mobile Number")
                address = st.text_area("Delivery Address")

                payment_method = st.radio(
                    "Choose Payment Method",
                    ["Cash on Delivery", "UPI (Demo)"]
                )

                if st.button("Generate Order Preview"):

                    if not customer_name or not mobile or not address:
                        st.warning("Please fill in all delivery details.")

                    else:
                        customer = st.session_state.get("customer")

                        if not customer:
                            st.warning("Please login before placing an order.")
                        else:
                            preview = requests.post(
                                f"{API_URL}/order/preview",
                                params={"customer_mobile": customer["mobile"]},
                                json={},
                                timeout=10
                            )
                            preview.raise_for_status()

                            st.session_state["checkout_preview"] = preview.json()
                            st.rerun()

                if "checkout_preview" in st.session_state:

                    preview_data = st.session_state["checkout_preview"]

                    st.markdown("### 📋 Order Preview")

                    for item in preview_data["items"]:
                        st.write(
                            f"{item['name']} × {item['quantity']} — ₹{item['price'] * item['quantity']}"
                        )

                    st.markdown(
                        f"## 💰 Total: ₹{preview_data['total_price']}"
                    )

                    st.caption("Preview expires in 5 minutes.")

                    if st.button("✅ Confirm My Order"):

                        try:
                            result = requests.post(
                                f"{API_URL}/order/place",
                                json={
                                    "confirmation_id": preview_data["confirmation_id"]
                                },
                                timeout=10
                            )

                            result.raise_for_status()

                            st.session_state["order_result"] = result.json()
                            st.session_state.pop("checkout_preview", None)
                            st.rerun()

                        except requests.RequestException as e:
                            st.error(f"Order placement failed: {e}")

            else:
                st.info("Your cart is empty.")

        except requests.RequestException as e:
            st.error(f"Unable to load cart: {e}")


# ---------- ORDER TRACKING ----------

elif page == "📦 Track Order":

    st.markdown("## 📦 Track Your Order")

    if st.button("🔄 Refresh Order Status"):
        st.rerun()

    try:
        response = requests.get(
            f"{API_URL}/orders",
            timeout=10
        )
        response.raise_for_status()

        customer = st.session_state.get("customer")

        orders_data = response.json()

        if customer:
            orders_data = [
            order for order in orders_data
            if order.get("customer_mobile") == customer["mobile"]
            ]
        else:
            orders_data = []
            st.warning("Please login to view your orders.")

        if orders_data:

            for order in orders_data:

                with st.container(border=True):

                    st.markdown("### 📦 Order Details")

                    st.write("Order ID:", order["order_id"])

                    current_status = order["status"]

                    status_steps = [
                        "PLACED",
                        "PREPARING",
                        "OUT_FOR_DELIVERY",
                        "DELIVERED"
                    ]

                    status_labels = [
                        "🛒 Order Placed",
                        "👨‍🍳 Preparing",
                        "🛵 Out for Delivery",
                        "✅ Delivered"
                    ]

                    st.markdown("### 🚚 Order Progress")

                    current_index = status_steps.index(current_status)

                    for index, label in enumerate(status_labels):

                        if index < current_index:
                            st.success("✓ " + label)

                        elif index == current_index:
                            st.info("📍 " + label + " — Current Status")

                        else:
                            st.caption("○ " + label)

                    st.markdown("---")

                    st.markdown("### 🍽️ Ordered Items")

                    for item in order["items"]:
                        st.write(
                            f"{item['name']} × {item['quantity']}"
                        )

                    st.markdown(
                        f"## 💰 Total: ₹{order['total_price']}"
                    )

        else:
            st.info("No orders found. Place your first order!")

    except requests.RequestException as e:
        st.error(f"Unable to track orders: {e}")

    except (KeyError, ValueError) as e:
        st.error(f"Unable to display order details: {e}")



# ---------- ADMIN PANEL ----------

elif page == "⚙️ Admin Panel":

    st.markdown("## ⚙️ Admin Dashboard")
    st.write("Manage customer orders and update delivery status.")

    if st.button("🔄 Refresh Orders"):
        st.rerun()

    try:
        response = requests.get(
            f"{API_URL}/orders",
            timeout=10
        )
        response.raise_for_status()

        orders_data = response.json()

        if orders_data:

            st.markdown("### 📋 Customer Orders")

            for order in orders_data:

                with st.container(border=True):

                    st.markdown("### 📦 " + order["order_id"])

                    st.write("Current Status:", order["status"])

                    st.write("Total Amount: ₹", order["total_price"])

                    st.markdown("#### 🍽️ Ordered Items")

                    for item in order["items"]:
                        st.write(
                            f"{item['name']} × {item['quantity']}"
                        )

                    status_options = [
                        "PLACED",
                        "PREPARING",
                        "OUT_FOR_DELIVERY",
                        "DELIVERED"
                    ]

                    selected_status = st.selectbox(
                        "Update Order Status",
                        status_options,
                        index=status_options.index(order["status"]),
                        key=f"status_{order['order_id']}"
                    )

                    if st.button(
                        "Update Status",
                        key=f"update_{order['order_id']}"
                    ):

                        update_response = requests.patch(
                            f"{API_URL}/orders/{order['order_id']}/status",
                            params={"status": selected_status},
                            timeout=10
                        )

                        update_response.raise_for_status()

                        st.success(
                            "Order status updated successfully!"
                        )

                        st.rerun()

        else:
            st.info("No customer orders available.")

    except requests.RequestException as e:
        st.error(f"Unable to manage orders: {e}")



# ---------- FOOTER ----------


st.markdown("---")
st.markdown(
    "<center>Made with ❤️ by Twiggy Genie | Smart Food Ordering Assistant</center>",
    unsafe_allow_html=True
)
