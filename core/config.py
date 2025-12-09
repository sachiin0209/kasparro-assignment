import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    DB_URL = os.getenv("DB_URL", "postgresql://postgres:postgres@db:5432/etl_db")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
    CSV_PATH = "sample.csv"
    RSS_URL = "https://news.google.com/rss"
