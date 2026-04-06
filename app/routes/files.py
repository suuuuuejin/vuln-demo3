from flask import Blueprint, request, render_template, send_from_directory, current_app
from app.services.file_service import save_uploaded_file, read_download_target

bp = Blueprint("files", __name__)


@bp.route("/upload", methods=["GET", "POST"])
def upload():
    if request.method == "POST":
        f = request.files["file"]
        filename, save_path = save_uploaded_file(f)
        return render_template("upload_result.html", filename=filename, save_path=save_path)
    return render_template("upload.html")


@bp.route("/uploads/<path:name>")
def uploads(name):
    return send_from_directory(current_app.config["UPLOAD_DIR"], name)


@bp.route("/download")
def download():
    name = request.args.get("name", "hello.txt")
    data, target = read_download_target(name)
    return data, 200, {
        "Content-Type": "application/octet-stream",
        "X-Debug-Path": target,
    }
