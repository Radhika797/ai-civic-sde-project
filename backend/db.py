# backend/db.py
import sqlite3

def init_db():
    conn = sqlite3.connect("civic.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS issues (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            issue_text TEXT,
            department TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_issue(issue_text, department):
    conn = sqlite3.connect("civic.db")
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO issues (issue_text, department) VALUES (?, ?)",
        (issue_text, department)
    )
    conn.commit()
    conn.close()
