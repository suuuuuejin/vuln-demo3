from app.db import fetch_all


def search_users(q: str):
    sql = f"SELECT id, username, role, email FROM users WHERE username LIKE '%{q}%' OR email LIKE '%{q}%'"
    return fetch_all(sql), sql


def search_posts(q: str):
    sql = f"SELECT id, author, title, body, is_private FROM posts WHERE title LIKE '%{q}%' OR body LIKE '%{q}%'"
    return fetch_all(sql), sql
