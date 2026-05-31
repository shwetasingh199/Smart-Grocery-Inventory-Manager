import streamlit as st
import pandas as pd

from database.database import conn

df = pd.read_sql(
    "SELECT * FROM grocery_items",
    conn
)
print(df.head())
st.title("⚠️ Alerts")

low_stock = df[
    df["quantity"] <= df["min_stock"]
]

if len(low_stock) > 0:

    st.error("Low Stock Items")

    st.dataframe(
        low_stock,
        use_container_width=True
    )

else:

    st.success(
        "No Low Stock Alerts"
    )
from datetime import datetime

today = datetime.today()

df["expiry_date"] = pd.to_datetime(
    df["expiry_date"]
)

expiry_items = df[
    (
        df["expiry_date"] - today
    ).dt.days <= 7
]

st.subheader(
    "Expiry Alerts"
)

st.dataframe(
    expiry_items
)