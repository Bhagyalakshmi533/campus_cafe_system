from flask import Flask, request, jsonify
import sqlite3
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DB_NAME = 'orders.db'

# Create orders table if it doesn't exist
def init_db():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                items TEXT NOT NULL,
                total_price REAL NOT NULL
            )
        ''')
        conn.commit()

# Route to place order
@app.route('/place-order', methods=['POST'])
def place_order():
    data = request.json
    items = data.get('items', [])
    total_price = data.get('total_price', 0)

    if not items:
        return jsonify({'status': 'error', 'message': 'No items received'}), 400

    try:
        with sqlite3.connect(DB_NAME) as conn:
            cursor = conn.cursor()
            cursor.execute('INSERT INTO orders (items, total_price) VALUES (?, ?)',
                           (str(items), total_price))
            conn.commit()
        return jsonify({'status': 'success', 'message': 'Order saved'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)}), 500

# Route to get all orders (admin)
@app.route('/orders', methods=['GET'])
def get_orders():
    with sqlite3.connect(DB_NAME) as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM orders')
        rows = cursor.fetchall()

    orders = [{'id': row[0], 'items': row[1], 'total_price': row[2]} for row in rows]
    return jsonify({'orders': orders})

@app.route('/')
def index():
    return " Cafeteria Backend Running! Use /place-order or /orders"

@app.route('/orders')
def view_orders():
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()
    c.execute("SELECT * FROM orders")
    orders = c.fetchall()
    conn.close()

    html = "<h2>All Orders</h2><ul>"
    for order in orders:
        html += f"<li><strong>{order[1]}</strong> — ₹{order[2]}</li>"
    html += "</ul>"

    return html



if __name__ == '__main__':
    init_db()
    app.run(debug=True)
