import io
from email.message import Message
from urllib.error import HTTPError, URLError

import pytest
from canarias_route_matrix import downloader


class FakeResponse(io.BytesIO):
    headers = Message()

    def geturl(self):
        return "https://example.test/final"


def run(monkeypatch, tmp_path, outcomes):
    """Download with scripted outcomes and return the waits between attempts."""
    waits = []
    pending = iter(outcomes)

    def fake_urlopen(*_args, **_kwargs):
        outcome = next(pending)
        if isinstance(outcome, BaseException):
            raise outcome
        return FakeResponse(outcome)

    monkeypatch.setattr(downloader, "urlopen", fake_urlopen)
    monkeypatch.setattr(downloader.time, "sleep", waits.append)
    try:
        downloader.download("https://example.test/map", tmp_path / "map", tmp_path / "map.json")
    finally:
        assert not list(tmp_path.glob(".map.*"))
    return waits


def http_error(code):
    return HTTPError("https://example.test/map", code, "error", Message(), None)


def test_download_outlasts_several_minutes_of_network_failures(monkeypatch, tmp_path):
    waits = run(monkeypatch, tmp_path, [URLError("unreachable")] * 7 + [http_error(503), b"map"])
    assert (tmp_path / "map").read_bytes() == b"map"
    assert sum(waits) >= 240


def test_download_gives_up_after_the_last_attempt(monkeypatch, tmp_path):
    with pytest.raises(URLError):
        run(monkeypatch, tmp_path, [URLError("unreachable")] * 9)


@pytest.mark.parametrize("error", [http_error(404), KeyboardInterrupt()])
def test_download_does_not_retry_permanent_failures(monkeypatch, tmp_path, error):
    with pytest.raises(type(error)):
        run(monkeypatch, tmp_path, [error])
