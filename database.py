import os
import sqlite3

DB = os.getenv("DATABASE_PATH", "starclick.db")

def connect():
    return sqlite3.connect(DB)

def init_db():
    with connect() as db:
        db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT DEFAULT '',
            first_name TEXT DEFAULT '',
            balance INTEGER DEFAULT 0,
            clicks INTEGER DEFAULT 0
        )
        """)

def get_user(user):
    uid = user["id"]
    with connect() as db:
        db.execute("""
        INSERT OR IGNORE INTO users
        (user_id, username, first_name)
        VALUES (?, ?, ?)
        """, (uid, user.get("username", ""),
              user.get("first_name", "Player")))
        db.execute("""
        UPDATE users SET username=?, first_name=?
        WHERE user_id=?
        """, (user.get("username", ""),
              user.get("first_name", "Player"), uid))
        row = db.execute(
            "SELECT balance, clicks FROM users WHERE user_id=?",
            (uid,)
        ).fetchone()
    return {"balance": row[0], "clicks": row[1]}

def add_click(user):
    uid = user["id"]
    with connect() as db:
        db.execute("""
        INSERT OR IGNORE INTO users
        (user_id, username, first_name)
        VALUES (?, ?, ?)
        """, (uid, user.get("username", ""),
              user.get("first_name", "Player")))
        db.execute("""
        UPDATE users SET balance=balance+1, clicks=clicks+1
        WHERE user_id=?
        """, (uid,))
        row = db.execute(
            "SELECT balance, clicks FROM users WHERE user_id=?",
            (uid,)
        ).fetchone()
    return {"balance": row[0], "clicks": row[1]}
