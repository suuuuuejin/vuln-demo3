from flask import Blueprint, request, render_template, redirect
from app.services.search_service import search_users, search_posts
from app.services.template_service import unsafe_render

bp = Blueprint("main", __name__)


@bp.route("/")
def index():
    return render_template("index.html")


@bp.route("/search")
def search():
    q = request.args.get("q", "")
    users, user_sql = search_users(q)
    posts, post_sql = search_posts(q)
    return render_template("search.html", q=q, users=users, posts=posts, user_sql=user_sql, post_sql=post_sql)


@bp.route("/echo")
def echo():
    msg = request.args.get("msg", "")
    return f"<h2>Echo</h2><div>{msg}</div>"


@bp.route("/render")
def render_card():
    name = request.args.get("name", "guest")
    bio = request.args.get("bio", "hello")
    return unsafe_render(name, bio)


@bp.route("/go")
def go():
    next_url = request.args.get("next", "/")
    return redirect(next_url)
