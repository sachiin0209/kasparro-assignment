import os
import sys

# Ensure project root is on sys.path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from ingestion.api_source import fetch_from_api


def test_gemini_fetch_shape():
    rec = fetch_from_api()
    assert "source" in rec
    assert "text" in rec
    assert "created_at" in rec
    assert isinstance(rec["text"], str)
    assert rec["text"] != ""
