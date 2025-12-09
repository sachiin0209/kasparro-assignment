# tests/test_api.py
import os
import sys

# Add project root (/app) to Python path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from main import app

def test_health():
    client = app.test_client()
    res = client.get("/health")
    assert res.status_code == 200
