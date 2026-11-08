from flask import Flask, request
import sqlite3

app = Flask(__name__)

def get_db():
    con = sqlite3.connect("lab.db")
    con.row_factory = sqlite3.Row
    return con

def init_db():
    con = get_db()
    cur = con.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT,
        password TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT,
        description TEXT
    )
    """)

    cur.execute("DELETE FROM users")
    cur.execute("DELETE FROM products")

    cur.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [
            ("admin", "admin123"),
            ("ivan", "12345"),
            ("olena", "qwerty")
        ]
    )

    cur.executemany(
        "INSERT INTO products (name, description) VALUES (?, ?)",
        [
            ("Ноутбук", "Потужний ноутбук"),
            ("Мишка", "Бездротова мишка"),
            ("Клавіатура", "Механічна клавіатура")
        ]
    )

    con.commit()
    con.close()

init_db()