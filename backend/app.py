from flask import Flask, jsonify, render_template, request
import sqlite3
from pathlib import Path
from flask import send_from_directory
 
app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

# Location of the SQLite database
DATABASE = Path(__file__).resolve().parent / "cafe.db"

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/menu")
def menu_page():
    return render_template("menu.html")

@app.get("/contact")
def contact_page():
    return render_template("contact.html")

@app.get("/status")
def status():
    return "Status: OK"

# Practice Cafe menu data
'''menu_items = [
    {
        "id": 1,
        "name": "Flat White",
        "category": "Drinks",
        "price": 4.5,
        "available": True
    },
    {
        "id": 2,
        "name": "Banana Bread",
        "category": "Food",
        "price": 5.0,
        "available": True
    },
    {
        "id": 3,
        "name": "Iced Chocolate",
        "category": "Drinks",
        "price": 6.5,
        "available": False
    },
    {
        "id": 4,
        "name": "Cappuccino",
        "category": "Drinks",
        "price": 4.0,
        "available": False
    }
]'''

@app.get("/api/menu")
def get_menu():
    # Connect to the database
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    # Retrieve menu records using SQL
    rows = connection.execute("""
        SELECT id, name, category, price, available
        FROM MenuItems
        ORDER BY id
    """).fetchall()

    connection.close()

    # Convert database records to dictionaries
    items = []
    for row in rows:
        item = dict(row)
        item["available"] = bool(item["available"])
        items.append(item)

    # Return the records as JSON
    return jsonify(items)

@app.post("/api/feedback")
def receive_feedback():
    # Read the JSON sent by JavaScript
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Please send JSON data."}), 400

    message = data.get("message")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Please enter a message."}), 400

    # Save the feedback to SQLite
    connection = sqlite3.connect(DATABASE)

    connection.execute(
        "INSERT INTO Feedback (message) VALUES (?)",
        (message.strip(),)
    )

    connection.commit()
    connection.close()

    # Return a confirmation to the webpage
    return jsonify({
        "response1": "Thank you! ",
        "response2": "Your feedback helps improve our services."
    }), 201

@app.get("/api/cafe-info")
def get_cafe_info():
    cafe_info = [{
        "cafe_name": "Sam's Amazing Breakfast",
        "opening_hours": "7am to 11am",
        "accepting_orders": True
    }]

    return jsonify(cafe_info)

@app.get("/api/available-drinks") # Endpoint
def get_available_drinks():
    connection = sqlite3.connect(DATABASE) # DB connection
    connection.row_factory = sqlite3.Row 
    # SQL query
    rows = connection.execute("""
        SELECT id, name, category, price, available
        FROM MenuItems
        WHERE category = 'Drink' AND available = 1
        ORDER BY price ASC
    """).fetchall() # Retrieve rows

    connection.close()

    drinks = []
    for row in rows: # Iterate rows
        drink = dict(row)
        drink["available"] = bool(drink["available"])
        drinks.append(drink)
    
    return jsonify(drinks) # Convert to printable JSON

@app.get("/api/order-details")
def get_order_details():
    # Connect to SQLite
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    # Retrieve records from related tables
    rows = connection.execute("""
        SELECT Orders.id AS order_id,
               Orders.customer_name,
               MenuItems.name AS menu_item,
               OrderItems.quantity,
               ROUND(MenuItems.price * OrderItems.quantity, 2)
                   AS line_total
        FROM Orders
        JOIN OrderItems
            ON Orders.id = OrderItems.order_id
        JOIN MenuItems
            ON OrderItems.menu_item_id = MenuItems.id
        ORDER BY Orders.id, MenuItems.id
    """).fetchall()

    connection.close()

    # Convert the records to JSON
    details = []
    for row in rows:
        details.append(dict(row))

    return jsonify(details)

@app.get("/api/order-totals")
def get_order_totals():
    # Connect to SQLite
    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    # Retrieve records from related tables
    rows = connection.execute("""
        SELECT Orders.id AS order_id,
               Orders.customer_name,
               MenuItems.name AS menu_item,
               OrderItems.quantity,
               ROUND(MenuItems.price * OrderItems.quantity, 2)
                   AS line_total
        FROM Orders
        JOIN OrderItems
            ON Orders.id = OrderItems.order_id
        JOIN MenuItems
            ON OrderItems.menu_item_id = MenuItems.id
        ORDER BY Orders.id, MenuItems.id
    """).fetchall()

    connection.close()

    # Convert the records to JSON
    details = []
    for row in rows:
        details.append(dict(row))

    return jsonify(details)

@app.get("/orders")
def orders_page():
    return render_template("orders.html")

@app.route("/service-worker.js")
def service_worker():
    return send_from_directory(
        app.static_folder,
        "service-worker.js"
    )

if __name__ == "__main__":
    app.run(debug=True, port=5050)