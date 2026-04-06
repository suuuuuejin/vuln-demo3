import os
import sqlite3


def init_db(app):
    os.makedirs(app.config["UPLOAD_DIR"], exist_ok=True)
    os.makedirs(app.config["FILES_DIR"], exist_ok=True)

    conn = sqlite3.connect(app.config["DATABASE"])
    cur = conn.cursor()
    cur.executescript(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            password TEXT,
            role TEXT,
            email TEXT,
            note TEXT,
            avatar TEXT,
            is_active INTEGER DEFAULT 1
        );

        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            author TEXT,
            title TEXT,
            body TEXT,
            is_private INTEGER DEFAULT 0
        );

        DELETE FROM users;
        DELETE FROM posts;

        INSERT INTO users (username, password, role, email, note, avatar) VALUES
            ('admin', 'admin123', 'admin', 'admin@example.local', 'top-secret admin memo', '/static/uploads/admin.png'),
            ('alice', 'alicepw', 'user', 'alice@example.local', 'Alice private note', '/static/uploads/alice.png'),
            ('bob', 'bobpw', 'user', 'bob@example.local', 'Bob private note', '/static/uploads/bob.png');

        INSERT INTO posts (author, title, body, is_private) VALUES
            ('admin', 'Quarterly Security Notes', 'Do not share debug PIN or backup db path.', 1),
            ('alice', 'Welcome', 'Hello team', 0),
            ('bob', 'Maintenance', 'Server patch next week', 0);
        """
    )
    conn.commit()
    conn.close()

    with open(os.path.join(app.config["FILES_DIR"], "hello.txt"), "w", encoding="utf-8") as f:
        f.write("sample downloadable file\n")

    with open(os.path.join(app.config["FILES_DIR"], "notes.txt"), "w", encoding="utf-8") as f:
        f.write("internal notes - not for guests\n")
