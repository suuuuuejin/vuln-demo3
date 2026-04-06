import os
from flask import current_app


def save_uploaded_file(file_storage):
    filename = file_storage.filename
    save_path = os.path.join(current_app.config["UPLOAD_DIR"], filename)
    file_storage.save(save_path)
    return filename, save_path


def read_download_target(name: str):
    target = os.path.join(current_app.config["FILES_DIR"], name)
    with open(target, "rb") as f:
        return f.read(), target
