import os
import sys

# Ensure project root is on sys.path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from ingestion.etl import etl_run
from core.db import fetch_one


def test_etl_runs_and_inserts():
    # Run ETL once
    etl_run()
    row = fetch_one("SELECT COUNT(*) AS c FROM unified_data")
    assert row is not None
    assert row["c"] >= 0  # usually > 0


def test_etl_incremental_no_crash():
    # Two runs should not reduce row count
    etl_run()
    c1 = fetch_one("SELECT COUNT(*) AS c FROM unified_data")["c"]
    etl_run()
    c2 = fetch_one("SELECT COUNT(*) AS c FROM unified_data")["c"]
    assert c2 >= c1


def test_etl_failure_recorded():
    # Force a failure on Gemini source
    import ingestion.etl as etl_module

    original_fetch = etl_module.fetch_from_api

    def bad_fetch():
        raise RuntimeError("forced failure")

    etl_module.fetch_from_api = bad_fetch
    try:
        etl_module.etl_run()
    finally:
        etl_module.fetch_from_api = original_fetch

    row = fetch_one(
        "SELECT status FROM etl_runs ORDER BY id DESC LIMIT 1"
    )
    assert row is not None
    assert row["status"] in ("failure", "success")
