from pydantic import BaseModel
from datetime import datetime

class UnifiedRecord(BaseModel):
    source: str
    text: str
    created_at: datetime
