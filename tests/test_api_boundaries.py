"""Regression tests using deterministic stand-ins; no network or API keys."""

import asyncio
from io import BytesIO
from pathlib import Path

import pytest
from fastapi import HTTPException, UploadFile

from ai_agent import api


class FakeResponse:
    def __init__(self, chunks, status_code=200, headers=None):
        self.chunks = chunks
        self.status_code = status_code
        self.headers = headers or {}
        self.closed = False
        self.read_chunks = 0

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.closed = True

    def raise_for_status(self):
        pass

    def iter_content(self, chunk_size):
        for chunk in self.chunks:
            self.read_chunks += 1
            yield chunk


def install_response(monkeypatch, response):
    def get(url, **kwargs):
        assert url == "https://example.org/data"
        assert kwargs["stream"] is True
        assert kwargs["allow_redirects"] is False
        return response

    monkeypatch.setattr(api, "_safe_public_url", lambda url: url)
    monkeypatch.setattr(api.requests, "get", get)


def test_fetch_json_streams_records_and_closes_response(monkeypatch):
    response = FakeResponse([b'{"results": [', b'{"amount": 10}]}'])
    install_response(monkeypatch, response)
    frame = api._fetch_json_frame("https://example.org/data")
    assert frame.to_dict(orient="records") == [{"amount": 10}]
    assert response.closed


def test_fetch_json_rejects_large_declared_body_without_reading(monkeypatch):
    response = FakeResponse([b"ignored"], headers={"content-length": "100"})
    install_response(monkeypatch, response)
    monkeypatch.setattr(api, "MAX_API_RESPONSE_BYTES", 5)

    with pytest.raises(ValueError, match="allowed size"):
        api._fetch_json_frame("https://example.org/data")

    assert response.read_chunks == 0
    assert response.closed


def test_fetch_json_stops_when_stream_exceeds_limit(monkeypatch):
    response = FakeResponse([b"123", b"456", b"ignored"])
    install_response(monkeypatch, response)
    monkeypatch.setattr(api, "MAX_API_RESPONSE_BYTES", 5)

    with pytest.raises(ValueError, match="allowed size"):
        api._fetch_json_frame("https://example.org/data")

    assert response.read_chunks == 2
    assert response.closed


def test_fetch_json_rejects_redirects_without_reading_body(monkeypatch):
    response = FakeResponse([b"ignored"], status_code=302)
    install_response(monkeypatch, response)
    with pytest.raises(ValueError, match="redirects"):
        api._fetch_json_frame("https://example.org/data")
    assert response.read_chunks == 0
    assert response.closed


def test_oversized_upload_removes_temporary_file_after_closing(monkeypatch, tmp_path):
    created = []
    original = api.tempfile.NamedTemporaryFile

    def create_in_test_directory(*args, **kwargs):
        handle = original(*args, dir=tmp_path, **kwargs)
        created.append(Path(handle.name))
        return handle

    monkeypatch.setattr(api.tempfile, "NamedTemporaryFile", create_in_test_directory)
    monkeypatch.setattr(api, "MAX_UPLOAD_BYTES", 4)
    file = UploadFile(filename="data.csv", file=BytesIO(b"column\nvalue\n"))

    with pytest.raises(HTTPException) as error:
        asyncio.run(api.upload_dataset(file))

    assert error.value.status_code == 413
    assert len(created) == 1
    assert not created[0].exists()
