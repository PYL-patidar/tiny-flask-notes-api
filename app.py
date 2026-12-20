from flask import Flask, jsonify

app = Flask(__name__)

# Notes are stored in memory. They reset whenever the app restarts.
notes = [
    {"id": 1, "text": "Learn Flask"},
    {"id": 2, "text": "Build a tiny API"}
]


@app.get("/")
def home():
    return "Welcome to the Tiny Notes API!"


@app.get("/notes")
def get_notes():
    return jsonify(notes)


@app.get("/health")
def health_check():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)
