from flask import Flask, jsonify, render_template, request

app = Flask(
    __name__,
    template_folder="../templates",
    static_folder="../static"
)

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
menu_items = [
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
]

@app.get("/api/menu")
def get_menu():
    return jsonify(menu_items)

@app.post("/api/feedback")
def receive_feedback():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "Please send JSON data."}), 400

    message = data.get("message")

    if not isinstance(message, str) or not message.strip():
        return jsonify({"error": "Please enter a message."}), 400

    print("Feedback received:", message.strip())

    return jsonify({
        "response": "Thank you for your feedback!"
    }), 200

if __name__ == "__main__":
    app.run(debug=True, port=5050)