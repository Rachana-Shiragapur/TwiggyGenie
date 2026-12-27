
from mcp.server.fastmcp import FastMCP
import requests

mcp = FastMCP("Twiggy Genie")

API_URL = "http://127.0.0.1:8000"


@mcp.tool()
def search_restaurants(city: str, cuisine: str = "") -> dict:
    """Search for restaurants in a city, optionally by cuisine."""
    params = {"city": city}

    if cuisine:
        params["cuisine"] = cuisine

    response = requests.get(
        f"{API_URL}/restaurants",
        params=params,
        timeout=15
    )
    response.raise_for_status()
    return response.json()


@mcp.tool()
def get_restaurant_menu(
    restaurant_id: str,
    diet: str = "",
    max_price: float = 0
) -> dict:
    """Get a restaurant menu with optional diet and price filters."""
    params = {}

    if diet:
        params["diet"] = diet

    if max_price > 0:
        params["max_price"] = max_price

    response = requests.get(
        f"{API_URL}/restaurants/{restaurant_id}/menu",
        params=params,
        timeout=15
    )
    response.raise_for_status()
    return response.json()


@mcp.tool()
def add_to_cart(dish_id: str, quantity: int = 1) -> dict:
    """Add a dish to the shopping cart."""
    response = requests.post(
        f"{API_URL}/cart/add",
        json={"dish_id": dish_id, "quantity": quantity},
        timeout=15
    )
    response.raise_for_status()
    return response.json()


@mcp.tool()
def view_cart() -> dict:
    """View cart items and total price."""
    response = requests.get(
        f"{API_URL}/cart",
        timeout=15
    )
    response.raise_for_status()
    return response.json()


@mcp.tool()
def preview_order() -> dict:
    """Preview the order and calculate the final bill."""
    response = requests.post(
        f"{API_URL}/order/preview",
        json={},
        timeout=15
    )
    response.raise_for_status()
    return response.json()



@mcp.tool()
def place_order(confirmation_id: str) -> dict:
    """Place the order using the confirmation ID from the latest order preview."""
    response = requests.post(
        f"{API_URL}/order/place",
        json={"confirmation_id": confirmation_id},
        timeout=15
    )
    response.raise_for_status()
    return response.json()


@mcp.tool()
def track_orders() -> dict:
    """Get the customer's placed orders."""
    response = requests.get(
        f"{API_URL}/orders",
        timeout=15
    )
    response.raise_for_status()
    return response.json()


if __name__ == "__main__":
    mcp.run()
