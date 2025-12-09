import csv
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Dict

BASE_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = BASE_DIR / "sample.csv"


def _parse_ts(value: str) -> datetime:
    value = value.strip()
    # ISO or YYYY-MM-DD fallback
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).replace(tzinfo=None)
    except Exception:
        return datetime.strptime(value, "%Y-%m-%d")


def fetch_from_csv(since: Optional[datetime] = None) -> List[Dict]:
    records: List[Dict] = []
    if not CSV_PATH.exists():
        return records

    with CSV_PATH.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            created_at = _parse_ts(row["created_at"])
            if since and created_at <= since:
                continue
            records.append(
                {
                    "source": "csv",
                    "text": row["text"],
                    "created_at": created_at,
                }
            )
    return records
