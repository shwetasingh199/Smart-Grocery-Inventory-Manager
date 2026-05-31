import sqlite3
import os

os.makedirs("database", exist_ok=True)

conn = sqlite3.connect(
    "database/grocery.db"
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS grocery_items(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    item_name TEXT,
    category TEXT,
    quantity REAL,
    unit TEXT,
    min_stock REAL,
    expiry_date TEXT
)
""")

conn.commit()

print("Database Created Successfully")

conn.close()