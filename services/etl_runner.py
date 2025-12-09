import threading
import time

from ingestion.etl import etl_run


def start_scheduler(interval_seconds: int = 300) -> None:
    """
    Start a background thread that runs the ETL periodically.
    """

    def _loop():
        while True:
            try:
                etl_run()
            except Exception as e:
                print(f"[ETL scheduler] error: {e}")
            time.sleep(interval_seconds)

    t = threading.Thread(target=_loop, daemon=True)
    t.start()
