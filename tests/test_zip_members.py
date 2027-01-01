"""Regression tests for ZIP member selection."""

import io
import zipfile

import pytest

from textxtract import SyncTextExtractor


def test_extract_zip_members_with_duplicate_names():
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as members:
        members.writestr("note.txt", "first note")
        with pytest.warns(UserWarning, match="Duplicate name"):
            members.writestr("note.txt", "second note")
    text = SyncTextExtractor().extract(archive.getvalue(), "notes.zip")
    assert text == ["first note", "second note"]
