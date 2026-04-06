from flask import Blueprint, request
from app.services.profile_service import get_user_by_id
from app.services.import_service import load_yaml, fetch_remote

bp = Blueprint("api", __name__)


@bp.route("/users/<user_id>")
def user_detail(user_id):
    row, sql = get_user_by_id(user_id)
    if not row:
        return {"error": "not found", "sql": sql}, 404
    return {
        "id": row["id"],
        "username": row["username"],
        "role": row["role"],
        "email": row["email"],
        "note": row["note"],
        "avatar": row["avatar"],
        "sql": sql,
    }


@bp.route("/import", methods=["POST"])
def import_yaml():
    raw = request.get_data(as_text=True)
    loaded = load_yaml(raw)
    return {"loaded": str(loaded)}


@bp.route("/fetch")
def fetch_url():
    url = request.args.get("url", "http://127.0.0.1:5000/")
    return fetch_remote(url)
