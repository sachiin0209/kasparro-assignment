import csv
from core.config import Config

def fetch_from_csv():
    rows = []
    with open(Config.CSV_PATH, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            rows.append({
                "source": "csv",
                "text": r["text"],
                "created_at": r["created_at"]
            })
    return rows
