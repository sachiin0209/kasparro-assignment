from datetime import datetime

from pydantic import BaseModel


class UnifiedRecord(BaseModel):
    source: str
    text: str
    created_at: datetime
