import os
import sys

# Ensure project root is on sys.path
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from main import app


def test_health():
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code in (200, 500)
    data = resp.get_json()
    assert "request_id" in data
    assert "db" in data


def test_data_endpoint():
    client = app.test_client()
    resp = client.get("/data")
    assert resp.status_code == 200
    data = resp.get_json()
    assert "data" in data
    assert "request_id" in data
    assert "page" in data
    assert "page_size" in data
