from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return "Practice Cafe Flask server is running!"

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
    }
]

@app.get("/api/menu")
def get_menu():
    return jsonify(menu_items)

if __name__ == "__main__":
    app.run(debug=True, port=5050)