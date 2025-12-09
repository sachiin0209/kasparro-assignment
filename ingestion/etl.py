from datetime import datetime
from typing import List, Dict, Optional

from core.db import run_query, fetch_one
from ingestion.api_source import fetch_from_api
from ingestion.csv_source import fetch_from_csv
from ingestion.rss_source import fetch_from_rss
from schemas.unified import UnifiedRecord

SOURCES = ["gemini", "csv", "rss"]


def _get_checkpoint(source_name: str) -> Optional[datetime]:
    row = fetch_one(
        "SELECT last_created_at FROM etl_checkpoints WHERE source_name = :source_name",
        {"source_name": source_name},
    )
    if row and row["last_created_at"]:
        return row["last_created_at"]
    return None


def _update_checkpoint(
    source_name: str,
    last_created_at: datetime,
    status: str,
    error_text: Optional[str],
) -> None:
    run_query(
        """
        INSERT INTO etl_checkpoints (
            source_name, last_created_at, last_run_at, last_success_at, last_status, last_error
        )
        VALUES (:source_name, :last_created_at, NOW(),
                CASE WHEN :status = 'success' THEN NOW() ELSE NULL END,
                :status, :error_text)
        ON CONFLICT (source_name) DO UPDATE
        SET last_created_at = EXCLUDED.last_created_at,
            last_run_at = EXCLUDED.last_run_at,
            last_success_at =
                CASE WHEN EXCLUDED.last_status = 'success'
                     THEN EXCLUDED.last_run_at
                     ELSE etl_checkpoints.last_success_at END,
            last_status = EXCLUDED.last_status,
            last_error = EXCLUDED.error_text;
        """,
        {
            "source_name": source_name,
            "last_created_at": last_created_at,
            "status": status,
            "error_text": error_text,
        },
    )


def _insert_run_start() -> int:
    started_at = datetime.utcnow()
    run_query(
        "INSERT INTO etl_runs (started_at, status) VALUES (:started_at, 'running')",
        {"started_at": started_at},
    )
    row = fetch_one(
        "SELECT id FROM etl_runs WHERE started_at = :started_at ORDER BY id DESC LIMIT 1",
        {"started_at": started_at},
    )
    return row["id"]


def _update_run_finish(
    run_id: int,
    status: str,
    records_processed: int,
    error_text: Optional[str],
) -> None:
    run_query(
        """
        UPDATE etl_runs
        SET finished_at = NOW(),
            status = :status,
            records_processed = :records_processed,
            error_text = :error_text
        WHERE id = :id
        """,
        {
            "id": run_id,
            "status": status,
            "records_processed": records_processed,
            "error_text": error_text,
        },
    )


def load_to_raw(record: Dict) -> None:
    run_query(
        """
        INSERT INTO raw_data (source, text, created_at)
        VALUES (:source, :text, :created_at)
        """,
        record,
    )


def load_to_unified(record: Dict) -> None:
    # Idempotent via UNIQUE (source, text)
    run_query(
        """
        INSERT INTO unified_data (source, text, created_at)
        VALUES (:source, :text, :created_at)
        ON CONFLICT (source, text) DO NOTHING
        """,
        record,
    )


def _process_source(source_name: str) -> int:
    last_created = _get_checkpoint(source_name)
    records: List[Dict] = []

    if source_name == "gemini":
        rec = fetch_from_api()
        records = [rec]
    elif source_name == "csv":
        records = fetch_from_csv(since=last_created)
    elif source_name == "rss":
        records = fetch_from_rss(since=last_created)
    else:
        return 0

    if not records:
        _update_checkpoint(source_name, last_created or datetime.utcnow(), "success", None)
        return 0

    count = 0
    latest_ts = last_created

    for rec in records:
        unified = UnifiedRecord(**rec)
        data = unified.model_dump()
        load_to_raw(data)
        load_to_unified(data)
        count += 1
        if latest_ts is None or data["created_at"] > latest_ts:
            latest_ts = data["created_at"]

    _update_checkpoint(source_name, latest_ts, "success", None)
    return count


def etl_run() -> None:
    run_id = _insert_run_start()
    total_processed = 0
    status = "success"
    error_text: Optional[str] = None

    try:
        for src in SOURCES:
            try:
                processed = _process_source(src)
                total_processed += processed
            except Exception as e:
                status = "failure"
                error_text = str(e)[:500]
                _update_checkpoint(src, datetime.utcnow(), "failure", error_text)
                # continue with other sources
    except Exception as e:
        status = "failure"
        error_text = str(e)[:500]
    finally:
        _update_run_finish(run_id, status, total_processed, error_text)
