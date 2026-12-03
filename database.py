
import sqlite3
import pandas as pd
from datetime import datetime
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "supportai.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                complaint TEXT NOT NULL,
                category TEXT,
                urgency TEXT,
                sentiment TEXT,
                summary TEXT,
                recommended_action TEXT,
                suggested_reply TEXT,
                status TEXT DEFAULT 'Open',
                created_at TEXT
            )
        """)


def save_ticket(complaint, result):
    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO tickets (
                complaint,
                category,
                urgency,
                sentiment,
                summary,
                recommended_action,
                suggested_reply,
                status,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            complaint,
            result.get("category", "Unknown"),
            result.get("urgency", "Unknown"),
            result.get("sentiment", "Unknown"),
            result.get("summary", ""),
            result.get("recommended_action", ""),
            result.get("suggested_reply", ""),
            "Open",
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))

        return cursor.lastrowid


def get_all_tickets():
    with get_connection() as conn:
        return pd.read_sql_query(
            "SELECT * FROM tickets ORDER BY id DESC",
            conn
        )


def update_ticket_status(ticket_id, status):
    with get_connection() as conn:
        conn.execute("""
            UPDATE tickets
            SET status = ?
            WHERE id = ?
        """, (status, ticket_id))


def delete_ticket(ticket_id):
    with get_connection() as conn:
        conn.execute(
            "DELETE FROM tickets WHERE id = ?",
            (ticket_id,)
        )


if __name__ == "__main__":
    init_db()
    print("Database created successfully!")
