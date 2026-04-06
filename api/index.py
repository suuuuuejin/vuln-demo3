import os

from app import create_app
from init_db import init_db

app = create_app()

# Vercel Functions run on a read-only filesystem except for /tmp.
# Use /tmp so the demo can boot and accept limited writes.
if os.getenv("VERCEL"):
    app.config["DATABASE"] = "/tmp/app.db"
    app.config["UPLOAD_DIR"] = "/tmp/uploads"
    app.config["FILES_DIR"] = "/tmp/files"

init_db(app)
