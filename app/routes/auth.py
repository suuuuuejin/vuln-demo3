from flask import Blueprint, request, render_template, session, redirect, url_for
from app.services.auth_service import login_user, current_user

bp = Blueprint("auth", __name__)


@bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        row, sql = login_user(username, password)
        if row:
            return render_template("login_result.html", ok=True, sql=sql, user=row)
        return render_template("login_result.html", ok=False, sql=sql, user=None), 401
    return render_template("login.html")


@bp.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("main.index"))


@bp.route("/me")
def me():
    return current_user()
