from flask import session
from app.db import fetch_all


def login_user(username: str, password: str):
    # SQL Injection vulnerability
    sql = f"SELECT id, username, role, email FROM users WHERE username = '{username}' AND password = '{password}'"
    rows = fetch_all(sql)
    if rows:
        row = rows[0]
        session["user_id"] = row["id"]
        session["username"] = row["username"]
        session["role"] = row["role"]
        session["email"] = row["email"]
        return row, sql
    return None, sql


def current_user():
    return {
        "user_id": session.get("user_id"),
        "username": session.get("username"),
        "role": session.get("role"),
        "email": session.get("email"),
    }
