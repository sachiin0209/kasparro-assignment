from ingestion.api_source import fetch_from_api
from ingestion.csv_source import fetch_from_csv
from ingestion.rss_source import fetch_from_rss
from schemas.unified import UnifiedRecord
from core.db import run_query

def load_to_raw(rec):
    run_query("""
        INSERT INTO raw_data (source, text, created_at)
        VALUES (:source, :text, :created_at)
    """, rec)

def load_to_unified(rec):
    run_query("""
        INSERT INTO unified_data (source, text, created_at)
        VALUES (:source, :text, :created_at)
        ON CONFLICT DO NOTHING
    """, rec)

def etl_run():
    print("Running ETL...")

    api_record = fetch_from_api()
    csv_records = fetch_from_csv()
    rss_records = fetch_from_rss()

    all_data = [api_record] + csv_records + rss_records

    for rec in all_data:
        valid = UnifiedRecord(**rec)

        load_to_raw(valid.dict())
        load_to_unified(valid.dict())

    print("ETL Completed")
