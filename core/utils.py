import uuid
from datetime import datetime, timezone


def make_request_id() -> str:
    return str(uuid.uuid4())


def utc_now() -> datetime:
    return datetime.now(timezone.utc)
