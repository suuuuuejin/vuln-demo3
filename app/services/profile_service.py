from app.db import fetch_all, execute


def get_user_by_id(user_id: str):
    sql = f"SELECT id, username, role, email, note, avatar, is_active FROM users WHERE id = {user_id}"
    rows = fetch_all(sql)
    return (rows[0] if rows else None), sql


def update_note(user_id: str, note: str):
    sql = f"UPDATE users SET note = '{note}' WHERE id = {user_id}"
    execute(sql)
    return sql


def mass_update_profile(form: dict, user_id: str):
    # mass assignment / privilege escalation style issue
    assignments = []
    for key, value in form.items():
        assignments.append(f"{key} = '{value}'")
    sql = f"UPDATE users SET {', '.join(assignments)} WHERE id = {user_id}"
    execute(sql)
    return sql
