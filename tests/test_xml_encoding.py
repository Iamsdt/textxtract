"""Regression tests for XML with an encoding declaration."""

import pytest

from textxtract import SyncTextExtractor


@pytest.mark.parametrize("encoding", ["UTF-8", "ISO-8859-1"])
def test_extract_xml_with_encoding_declaration(encoding):
    xml = f'<?xml version="1.0" encoding="{encoding}"?><root>caf\u00e9</root>'
    text = SyncTextExtractor().extract(
        xml.encode(encoding), "sample.xml", config={"encoding": encoding}
    )
    assert text == "caf\u00e9"
