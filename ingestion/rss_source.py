from datetime import datetime
from time import mktime
from typing import List, Optional, Dict

import feedparser

# Indian news top stories – good for demo
RSS_URL = "https://timesofindia.indiatimes.com/rssfeedstopstories.cms"


def fetch_from_rss(since: Optional[datetime] = None) -> List[Dict]:
    feed = feedparser.parse(RSS_URL)
    records: List[Dict] = []

    for entry in feed.entries[:10]:
        if getattr(entry, "published_parsed", None):
            created_at = datetime.fromtimestamp(mktime(entry.published_parsed))
        else:
            created_at = datetime.utcnow()

        if since and created_at <= since:
            continue

        title = getattr(entry, "title", "").strip()
        records.append(
            {
                "source": "rss",
                "text": title,
                "created_at": created_at,
            }
        )

    return records
