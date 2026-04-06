from flask import Blueprint, request, render_template, session
from app.db import fetch_all
from app.services.system_service import ping_host
from app.services.profile_service import update_note, mass_update_profile

bp = Blueprint("admin", __name__)


@bp.route("/")
def dashboard():
    if session.get("role") != "admin":
        return "Admins only", 403
    rows = fetch_all("SELECT id, username, password, role, email, note, is_active FROM users")
    return render_template("admin.html", rows=rows)


@bp.route("/diag")
def diag():
    if not session.get("username"):
        return "login required", 401
    host = request.args.get("host", "127.0.0.1")
    output, cmd = ping_host(host)
    return render_template("diag.html", output=output, cmd=cmd)


@bp.route("/note", methods=["POST"])
def note():
    if not session.get("username"):
        return "login required", 401
    user_id = request.form.get("user_id", session.get("user_id", "0"))
    note = request.form.get("note", "")
    sql = update_note(user_id, note)
    return {"ok": True, "sql": sql}


@bp.route("/profile", methods=["POST"])
def profile_update():
    if not session.get("username"):
        return "login required", 401
    user_id = request.form.get("user_id", session.get("user_id", "0"))
    sql = mass_update_profile(dict(request.form), user_id)
    return {"ok": True, "sql": sql}
