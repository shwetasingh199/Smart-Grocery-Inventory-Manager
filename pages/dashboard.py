import streamlit as st
import pandas as pd

from database.database import conn

df = pd.read_sql(
    "SELECT * FROM grocery_items",
    conn
)

st.title("📊 Dashboard")

total_items = len(df)

total_quantity = df["quantity"].sum()

col1,col2 = st.columns(2)

col1.metric(
    "Total Products",
    total_items
)

col2.metric(
    "Total Quantity",
    total_quantity
)


import plotly.express as px

chart = px.pie(
    df,
    names="category",
    values="quantity",
    title="Inventory Distribution"
)

st.plotly_chart(
    chart,
    use_container_width=True
)