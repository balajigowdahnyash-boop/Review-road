"""Opt-in local SQLite inspection store. Not a multi-user service."""
import sqlite3
from contextlib import closing
from datetime import datetime, timezone

def connect(path):
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute("""CREATE TABLE IF NOT EXISTS reports (
        id INTEGER PRIMARY KEY, created_at TEXT NOT NULL,
        road TEXT NOT NULL, issue TEXT NOT NULL, details TEXT NOT NULL)""")
    return db

def save_report(path, road, issue, details):
    values = [v.strip() for v in (road, issue, details)]
    if not all(values) or any(len(v) > limit for v, limit in zip(values, (200, 100, 4000))):
        raise ValueError("Required fields exceed limits (200/100/4000 characters) or are empty.")
    with closing(connect(path)) as db, db:
        cursor = db.execute("INSERT INTO reports(created_at, road, issue, details) VALUES (?, ?, ?, ?)",
                            (datetime.now(timezone.utc).isoformat(), *values))
        return cursor.lastrowid

def list_reports(path):
    with closing(connect(path)) as db:
        return [dict(row) for row in db.execute("SELECT * FROM reports ORDER BY id DESC LIMIT 1000")]

def delete_report(path, report_id):
    with closing(connect(path)) as db, db:
        return db.execute("DELETE FROM reports WHERE id = ?", (report_id,)).rowcount > 0
