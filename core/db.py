from typing import Optional, Dict, Any, List

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine
from core.config import Config

engine: Engine = create_engine(Config.DB_URL, future=True)


def run_query(query: str, args: Optional[Dict[str, Any]] = None):
    with engine.begin() as conn:
        return conn.execute(text(query), args or {})


def fetch_all(query: str, args: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
    with engine.begin() as conn:
        result = conn.execute(text(query), args or {})
        return [row._mapping for row in result]


def fetch_one(query: str, args: Optional[Dict[str, Any]] = None) -> Optional[Dict[str, Any]]:
    with engine.begin() as conn:
        result = conn.execute(text(query), args or {})
        row = result.first()
        return row._mapping if row else None
