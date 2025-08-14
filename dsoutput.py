# Streamlit UI
import streamlit as st
import pandas as pd
from app import add_customer, add_menu_item, place_order, view_orders, update_order_status, get_db_connection

menu = ["Add Customer", "Add Menu Item", "Place Order", "View Orders", "Update Order Status"]
choice = st.sidebar.selectbox("Select an Option", menu)

if choice == "Add Customer":
    st.subheader("➕ Add New Customer")
    name = st.text_input("Customer Name")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    if st.button("Add Customer"):
        add_customer(name, email, phone)

elif choice == "Add Menu Item":
    st.subheader("🍔 Add New Menu Item")
    name = st.text_input("Item Name")
    price = st.number_input("Price", min_value=0.01, step=0.01)
    category = st.text_input("Category")
    if st.button("Add Item"):
        add_menu_item(name, price, category)

elif choice == "Place Order":
    st.subheader("🛒 Place a New Order")
    conn = get_db_connection()
    customers = pd.read_sql("SELECT customer_id, name FROM customers", conn)
    menu_items = pd.read_sql("SELECT item_id, name FROM menu_items", conn)
    conn.close()

    if not customers.empty and not menu_items.empty:
        customer = st.selectbox("Select Customer", customers["name"])
        customer_id = customers[customers["name"] == customer]["customer_id"].values[0]

        items = []
        for _, row in menu_items.iterrows():
            quantity = st.number_input(f"{row['name']} (Qty)", min_value=0, step=1, key=row['item_id'])
            if quantity > 0:
                items.append((row["item_id"], quantity))

        if st.button("Place Order"):
            if items:
                place_order(customer_id, items)
            else:
                st.warning("⚠️ Please select at least one item.")
    else:
        st.warning("⚠️ No customers or menu items available!")

elif choice == "View Orders":
    st.subheader("📋 All Orders")
    df = view_orders()

    if not df.empty:
        page_size = 10
        total_pages = len(df) // page_size + (1 if len(df) % page_size else 0)
        page = st.number_input("Page", min_value=1, max_value=total_pages, step=1) - 1

        st.dataframe(df.iloc[page * page_size:(page + 1) * page_size])
    else:
        st.warning("⚠️ No orders found!")

elif choice == "Update Order Status":
    st.subheader("📝 Update Order Status")
    conn = get_db_connection()
    orders = pd.read_sql("SELECT order_id, order_status FROM orders", conn)
    conn.close()

    if not orders.empty:
        order_id = st.selectbox("Select Order", orders["order_id"])
        status = st.selectbox("New Status", ["Pending", "Preparing", "Completed"])

        if st.button("Update Status"):
            update_order_status(order_id, status)
    else:
        st.warning("⚠️ No orders available to update!")

