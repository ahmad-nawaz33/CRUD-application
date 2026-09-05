import os
import psycopg2
from psycopg2.extras import RealDictCursor


DATABASE_URL = os.getenv("DATABASE_URL")


def get_connection():
    return psycopg2.connect(
        DATABASE_URL,
        cursor_factory=RealDictCursor
    )


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT COUNT(*) AS count FROM tasks
    """)

    count = cursor.fetchone()["count"]

    if count == 0:
        sample_tasks = [
            ("Learn FastAPI", 0),
            ("Complete CRUD Assignment", 0),
            ("Push Project to GitHub", 0)
        ]

        cursor.executemany(
            "INSERT INTO tasks (title, done) VALUES (%s, %s)",
            sample_tasks
        )

    conn.commit()
    cursor.close()
    conn.close()