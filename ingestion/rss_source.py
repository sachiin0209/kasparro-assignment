import feedparser
from datetime import datetime
from core.config import Config

def fetch_from_rss():
    feed = feedparser.parse(Config.RSS_URL)
    rows = []
    for entry in feed.entries[:5]:
        rows.append({
            "source": "rss",
            "text": entry.title,
            "created_at": datetime.utcnow().isoformat()
        })
    return rows
