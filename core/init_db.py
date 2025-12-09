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

-- Checkpoint table for incremental ingestion
CREATE TABLE IF NOT EXISTS etl_checkpoints (
    source_name TEXT PRIMARY KEY,
    last_created_at TIMESTAMP,
    last_run_at TIMESTAMP,
    last_success_at TIMESTAMP,
    last_status TEXT,
    last_error TEXT
);

-- Run metadata for /stats and debugging
CREATE TABLE IF NOT EXISTS etl_runs (
    id SERIAL PRIMARY KEY,
    started_at TIMESTAMP NOT NULL,
    finished_at TIMESTAMP,
    status TEXT,
    records_processed INTEGER DEFAULT 0,
    error_text TEXT
);
"""


def init_db() -> None:
    # Simple retry loop so we don't crash if DB isn't ready yet
    for attempt in range(10):
        try:
            run_query(DDL)
            print("✅ DB tables ensured (raw_data, unified_data, etl_checkpoints, etl_runs)")
            return
        except OperationalError as e:
            print(f"DB not ready yet (attempt {attempt + 1}/10): {e}")
            time.sleep(2)

    # If we reach here, DB never became available
    raise RuntimeError("Could not initialize DB after multiple attempts")
