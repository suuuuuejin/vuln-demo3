import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    SECRET_KEY = "dev-secret-key-please-change"  # hardcoded secret
    DEBUG = True
    DATABASE = os.path.join(BASE_DIR, "app.db")
    UPLOAD_DIR = os.path.join(BASE_DIR, "app", "static", "uploads")
    FILES_DIR = os.path.join(BASE_DIR, "files")
    ALLOWED_UPLOADS = {"png", "jpg", "jpeg", "gif", "txt", "html", "svg"}
