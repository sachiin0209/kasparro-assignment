import time
from ingestion.etl import etl_run

def start_scheduler():
    while True:
        etl_run()
        time.sleep(60)
