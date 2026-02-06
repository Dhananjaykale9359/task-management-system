"""
database.py
----------------
Creates DB connection for each request.

FastAPI requires:
- plain generator with yield
- NOT @contextmanager
"""

import psycopg2
from psycopg2.extras import RealDictCursor
import os
from dotenv import load_dotenv

load_dotenv()


def get_db():
    """
    Dependency that provides DB cursor.

    Flow:
    1. open connection
    2. yield cursor
    3. auto close after request
    """

    conn = psycopg2.connect(
        host=os.getenv("DB_HOST"),
        database=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASS"),
        port=os.getenv("DB_PORT")
    )

    cursor = conn.cursor(cursor_factory=RealDictCursor)

    try:
        yield cursor   # ✅ FastAPI handles this
        conn.commit()
    finally:
        cursor.close()
        conn.close()
