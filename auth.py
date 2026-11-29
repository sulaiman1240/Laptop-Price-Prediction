"""Signup and login logic with input validation and password hashing."""
import re

import bcrypt

import database


def signup(username, email, password, confirm_password):
    username = username.strip()
    email = email.strip().lower()

    if not re.fullmatch(r"[A-Za-z0-9_]{3,20}", username):
        return False, "Username must be 3-20 characters (letters, numbers, or _)."
    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return False, "Please enter a valid email address."
    if len(password) < 8 or not re.search(r"[A-Za-z]", password) or not re.search(r"\d", password):
        return False, "Password must be at least 8 characters and include a letter and a number."
    if len(password.encode()) > 72:
        return False, "Password is too long."
    if password != confirm_password:
        return False, "Passwords do not match."

    password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    if not database.add_user(username, email, password_hash):
        return False, "Username or email is already registered."
    return True, "Account created successfully. Please log in."


def login(username, password):
    user = database.get_user(username.strip())

    if user is None or len(password.encode()) > 72:
        return False
    return bcrypt.checkpw(password.encode(), user[2].encode())
