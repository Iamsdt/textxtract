"""Regression tests for encoded JSON input."""

import json

from textxtract import SyncTextExtractor


def test_extract_json_with_utf8_bom():
    raw = '{"name": "caf\u00e9"}'.encode("utf-8-sig")
    text = SyncTextExtractor().extract(raw, "sample.json")
    assert json.loads(text) == {"name": "caf\u00e9"}
