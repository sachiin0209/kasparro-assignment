# core/init_db.py
import time
from sqlalchemy.exc import OperationalError

from core.db import run_query

DDL = """
CREATE TABLE IF NOT EXISTS raw_data (
    id SERIAL PRIMARY KEY,
    source TEXT,
    text TEXT,
    created_at TIMESTAMP
);

CREATE TABLE IF NOT EXISTS unified_data (
    id SERIAL PRIMARY KEY,
    source TEXT,
    text TEXT,
    created_at TIMESTAMP,
    UNIQUE (source, text)
);
"""


def init_db(max_retries: int = 10, delay_seconds: int = 2) -> None:
    """
    Ensure raw_data and unified_data tables exist.

    Retries a few times on startup so we don't crash if Postgres
    isn't ready the first time the app starts.
    """
    for attempt in range(1, max_retries + 1):
        try:
            run_query(DDL)
            print("✅ DB tables ensured (raw_data, unified_data)")
            return
        except OperationalError as e:
            print(
                f"DB not ready yet (attempt {attempt}/{max_retries}): {e}"
            )
            time.sleep(delay_seconds)

    # If we get here, DB never became available
    raise RuntimeError("Could not connect to database after retries in init_db()")
