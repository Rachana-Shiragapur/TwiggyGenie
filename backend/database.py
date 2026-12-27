
import sqlite3
import json
import os

DB_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "twiggy_genie.db"
)


def get_connection():
    return sqlite3.connect(DB_PATH)


def initialize_database():

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            status TEXT NOT NULL,
            items TEXT NOT NULL,
            total_price REAL NOT NULL
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            mobile TEXT PRIMARY KEY,
            name TEXT NOT NULL
        )
    """)
    cursor.execute("PRAGMA table_info(orders)")
    columns = [column[1] for column in cursor.fetchall()]

    if "customer_mobile" not in columns:
        cursor.execute(
            "ALTER TABLE orders ADD COLUMN customer_mobile TEXT DEFAULT ''"
        )

    connection.commit()
    connection.close()


def save_order(order):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO orders
        (order_id, status, items, total_price, customer_mobile)
        VALUES (?, ?, ?, ?, ?)
    """, (
        order["order_id"],
        order["status"],
        json.dumps(order["items"]),
        order["total_price"],
        order.get("customer_mobile", "")
    ))

    connection.commit()
    connection.close()

def get_all_orders():

    connection = get_connection()
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()
    cursor.execute("SELECT * FROM orders")

    rows = cursor.fetchall()
    connection.close()

    orders = []

    for row in rows:
        orders.append({
            "order_id": row["order_id"],
            "status": row["status"],
            "items": json.loads(row["items"]),
            "total_price": row["total_price"],
            "customer_mobile": row["customer_mobile"]
        })

    return orders


def update_saved_order_status(order_id, status):

    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE orders
        SET status = ?
        WHERE order_id = ?
    """, (status, order_id))

    connection.commit()
    updated = cursor.rowcount > 0
    connection.close()

    return updated
def save_customer(name, mobile):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO customers (mobile, name)
        VALUES (?, ?)
    """, (mobile, name))

    connection.commit()
    connection.close()


def get_customer(mobile):
    connection = get_connection()
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM customers WHERE mobile = ?",
        (mobile,)
    )

    customer = cursor.fetchone()
    connection.close()

    if customer:
        return {
            "name": customer["name"],
            "mobile": customer["mobile"]
        }

    return None