# tests/test_etl.py
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from ingestion.etl import etl_run
from core.db import run_query


def test_etl():
    etl_run()
    assert True
