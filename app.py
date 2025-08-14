import streamlit as st
import mysql.connector
import pandas as pd


import os

# Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",  # Change if needed
        password="Abinaya09!",  # Change if needed
        database="restaurant_order_management"
    )

# Function to Add Customer


def add_customer(name, email, phone):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO customers (name, email, phone) VALUES (%s, %s, %s)", (name, email, phone))
        conn.commit()
        st.success("✅ Customer added successfully!")
    except mysql.connector.Error as err:
        st.error(f"❌ Error: {err}")
    finally:
        cursor.close()
        conn.close()

# Function to Add Menu Item
def add_menu_item(name, price, category):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO menu_items (name, price, category) VALUES (%s, %s, %s)", (name, price, category))
        conn.commit()
        st.success("✅ Menu item added successfully!")
    except mysql.connector.Error as err:
        st.error(f"❌ Error: {err}")
    finally:
        cursor.close()
        conn.close()

# Function to Place Order
def place_order(customer_id, items):
    try:
        customer_id = int(customer_id)
        conn = get_db_connection()
        cursor = conn.cursor()

        # Insert Order
        cursor.execute("INSERT INTO orders (customer_id) VALUES (%s)", (customer_id,))
        order_id = cursor.lastrowid

        # Insert Order Items
        for item_id, quantity in items:
            cursor.execute("INSERT INTO order_items (order_id, item_id, quantity) VALUES (%s, %s, %s)",
                           (order_id, item_id, quantity))

        conn.commit()
        st.success(f"✅ Order placed successfully! Order ID: {order_id}")

    except mysql.connector.Error as err:
        st.error(f"❌ Error: {err}")

    finally:
        cursor.close()
        conn.close()
def view_orders():
    conn = get_db_connection()
    query = """
    SELECT o.order_id, c.name AS customer_name, o.order_status, o.order_date 
    FROM orders o 
    JOIN customers c ON o.customer_id = c.customer_id
    """
    df = pd.read_sql(query, conn)
    conn.close()
    return df

# Function to View Orders with Pagination
def update_order_status(order_id, status):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("UPDATE orders SET order_status = %s WHERE order_id = %s", (status, order_id))
        conn.commit()
        st.success(f"✅ Order {order_id} updated to {status}!")
    except mysql.connector.Error as err:
        st.error(f"❌ Error: {err}")
    finally:
        cursor.close()
        conn.close()

# Function to Update Order Status
st.title("🍽️ Restaurant Order Management System")

