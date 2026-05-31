import streamlit as st
import pandas as pd

from database.database import conn
cursor = conn.cursor()

st.title("📦 Inventory Management")

with st.form("item_form"):

    item = st.text_input("Item Name")

    category = st.selectbox(
        "Category",
        [
            "Dairy",
            "Vegetables",
            "Fruits",
            "Snacks",
            "Others"
        ]
    )

    quantity = st.number_input(
        "Quantity",
        min_value=0.0
    )

    unit = st.selectbox(
        "Unit",
        ["kg", "litre", "packet", "piece"]
    )

    min_stock = st.number_input(
        "Minimum Stock Level",
        min_value=0.0
    )

    expiry = st.date_input(
        "Expiry Date"
    )

    submit = st.form_submit_button(
        "Add Item"
    )

    if submit:

        cursor.execute("""
        INSERT INTO grocery_items
        (
            item_name,
            category,
            quantity,
            unit,
            min_stock,
            expiry_date
        )
        VALUES(?,?,?,?,?,?)
        """,
        (
            item,
            category,
            quantity,
            unit,
            min_stock,
            str(expiry)
        ))

        conn.commit()

        st.success("Item Added Successfully")

df = pd.read_sql(
    "SELECT * FROM grocery_items",
    conn
)

st.dataframe(
    df,
    use_container_width=True
)
item_id = st.number_input(
    "Item ID"
)

add_qty = st.number_input(
    "Add Quantity",
    min_value=0.0
)

if st.button("Update Quantity"):

    cursor.execute("""
    UPDATE grocery_items
    SET quantity = quantity + ?
    WHERE id = ?
    """,
    (
        add_qty,
        item_id
    ))

    conn.commit()

    st.success("Quantity Updated")