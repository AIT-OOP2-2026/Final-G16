import sqlite3
from pathlib import Path

from flask import Flask, render_template

from routes_list import show_list

app = Flask(__name__)
app.add_url_rule("/list", "item_list", show_list)
DB_PATH = Path(__file__).parent / "closet.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            image_file TEXT NOT NULL,  -- static/uploads内のファイル名
            season     TEXT NOT NULL,  -- 春・夏・秋・冬
            shape      TEXT NOT NULL,  -- トップス・パンツなど
            color      TEXT NOT NULL,
            memo       TEXT NOT NULL DEFAULT '',
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )
    """)
    conn.commit()
    conn.close()


init_db()


@app.route("/")
def index():
    conn = get_db()
    item_count = conn.execute("SELECT COUNT(*) FROM items").fetchone()[0]
    conn.close()
    return render_template("index.html", item_count=item_count)


@app.route("/registration")
def registration():
    return render_template("registration.html")


@app.route("/coordination")
def coordination():
    return render_template("coordination.html")


if __name__ == "__main__":
    app.run(debug=True)