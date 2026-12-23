import os
import time

import psycopg
from flask import Flask, jsonify, request

app = Flask(__name__)


def get_connection():
    """Open a new database connection using DATABASE_URL."""
    return psycopg.connect(os.environ["DATABASE_URL"])


def init_db(retries=10, delay=2):
    """Create the notes table. Retry because the database may start slowly."""
    for attempt in range(1, retries + 1):
        try:
            with get_connection() as conn:
                conn.execute(
                    "CREATE TABLE IF NOT EXISTS notes ("
                    "id SERIAL PRIMARY KEY, "
                    "content TEXT NOT NULL)"
                )
            return
        except psycopg.OperationalError:
            if attempt == retries:
                raise
            print(f"Database not ready, retrying ({attempt}/{retries})...")
            time.sleep(delay)


@app.get("/")
def home():
    return "Welcome to the Notes App!"


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/notes")
def list_notes():
    with get_connection() as conn:
        rows = conn.execute("SELECT id, content FROM notes ORDER BY id").fetchall()
    return jsonify([{"id": r[0], "content": r[1]} for r in rows])


@app.post("/notes")
def add_note():
    data = request.get_json(silent=True)
    content = data.get("content") if isinstance(data, dict) else None
    if not isinstance(content, str) or not content.strip():
        return jsonify(error="content is required"), 400

    with get_connection() as conn:
        row = conn.execute(
            "INSERT INTO notes (content) VALUES (%s) RETURNING id", (content,)
        ).fetchone()
    return jsonify(id=row[0], content=content), 201


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=8000)