import streamlit as st
import pandas as pd

from database.database import conn

df = pd.read_sql(
    "SELECT * FROM grocery_items",
    conn
)

st.title("🛍 Shopping List")

shopping = df[
    df["quantity"] <= df["min_stock"]
]

st.dataframe(
    shopping[
        [
            "item_name",
            "quantity",
            "min_stock"
        ]
    ]
)