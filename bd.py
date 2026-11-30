import sqlite3
from pathlib import Path
import os

Ancien_DB_PATH = Path(__file__).with_name("tasks.db")

DB_PATH=os.getenv("DB_PATH",str(Ancien_DB_PATH))

def get_db_connection():
    return sqlite3.connect(DB_PATH)


def init_db():
    connection = get_db_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0
                    CHECK (done IN (0, 1))
            )
        """)
        connection.commit()
    finally:
        connection.close()


if __name__ == "__main__":
    init_db()
    print("Task table created successfully")