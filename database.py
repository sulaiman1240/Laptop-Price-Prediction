"""SQLite functions for user accounts."""
import sqlite3
from contextlib import closing
from pathlib import Path

DB_PATH = Path(__file__).parent / "users.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_users_table():
    with closing(get_connection()) as conn, conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                email TEXT NOT NULL UNIQUE,
                password_hash TEXT NOT NULL
            )
        """)


def add_user(username, email, password_hash):
    try:
        with closing(get_connection()) as conn, conn:
            conn.execute(
                "INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)",
                (username, email, password_hash),
            )
        return True
    except sqlite3.IntegrityError:
        return False


def get_user(username):
    with closing(get_connection()) as conn:
        return conn.execute(
            "SELECT username, email, password_hash FROM users WHERE username = ?",
            (username,),
        ).fetchone()
