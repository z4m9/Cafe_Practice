from flask import Flask

app = Flask(__name__)

@app.get("/")
def home():
    return "Practice Cafe Flask server is running!"

@app.get("/status")
def status():
    return "OK"

if __name__ == "__main__":
    app.run(debug=True, port=5050)