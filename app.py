
from flask import Flask, render_template, jsonify
import requests
import sqlite3
from datetime import datetime

app = Flask(__name__)

DATABASE = "quotes.db"


def init_db():
    conn = sqlite3.connect(DATABASE)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT UNIQUE,
            author TEXT,
            fetched_at TEXT
        )
    """)
    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get_quote")
def get_quote():
    try:
        response = requests.get(
            "https://dummyjson.com/quotes/random",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()

        quote = data["quote"]
        author = data["author"]

        conn = sqlite3.connect(DATABASE)
        conn.execute(
            "INSERT OR IGNORE INTO quotes (text, author, fetched_at) VALUES (?, ?, ?)",
            (quote, author, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
        conn.commit()
        conn.close()

        return jsonify({
            "quote": quote,
            "author": author
        })

    except Exception:
        return jsonify({
            "error": "Unable to fetch a quote. Please try again."
        }), 503


@app.route("/history")
def history():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row

    rows = conn.execute(
        "SELECT text, author, fetched_at FROM quotes ORDER BY id DESC LIMIT 10"
    ).fetchall()

    conn.close()

    return jsonify([dict(row) for row in rows])


if __name__ == "__main__":
    init_db()
    app.run(debug=True)
