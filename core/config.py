import os


class Config:
    # Postgres connection URL
    DB_URL = os.getenv("DB_URL", "postgresql://postgres:postgres@db:5432/etl_db")

    # Gemini API key (never hard-code)
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
