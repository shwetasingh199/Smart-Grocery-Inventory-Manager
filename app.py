import streamlit as st

st.set_page_config(
    page_title="Smart Grocery Manager",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 Smart Grocery Inventory Manager")

st.markdown("""
Manage inventory, monitor expiry dates,
track low stock items and generate shopping lists.
""")

st.success("Choose a page from the sidebar.")