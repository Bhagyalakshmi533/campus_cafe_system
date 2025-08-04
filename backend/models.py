import sqlite3
import os

# Define path to the database file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "database.db")

# Function to create table (run this once to set up DB)
def create_table():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT NOT NULL,
            quantity INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

# Function to insert order items into the table
def insert_order(order_items):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    for item in order_items:
        cursor.execute("INSERT INTO orders (item_name, quantity) VALUES (?, ?)",
                       (item['name'], item['count']))
    conn.commit()
    conn.close()

# Optional: function to fetch all orders
def fetch_all_orders():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM orders")
    rows = cursor.fetchall()
    conn.close()
    return rows
