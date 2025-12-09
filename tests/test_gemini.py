# tests/test_gemini.py
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from ingestion.api_source import fetch_from_api


def test_gemini_api():
    rec = fetch_from_api()
    assert "text" in rec
