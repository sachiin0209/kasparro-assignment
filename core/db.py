from sqlalchemy import create_engine, text
from core.config import Config

engine = create_engine(Config.DB_URL, echo=False)

def run_query(query, args=None):
    with engine.begin() as conn:
        return conn.execute(text(query), args or {})
