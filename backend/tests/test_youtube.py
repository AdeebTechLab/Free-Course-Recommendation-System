import httpx
from app.config import settings
from app.services import youtube_service


FAKE = {"items": [
    {"id": {"videoId": "abc123"}, "snippet": {"title": "Biology Full Course &amp; More", "channelTitle": "BioChannel", "publishedAt": "2024-01-01T00:00:00Z", "thumbnails": {"medium": {"url": "https://i.ytimg.com/vi/abc123/mqdefault.jpg"}}}},
    {"id": {"videoId": "def456"}, "snippet": {"title": "Cells Explained", "channelTitle": "EduLab", "publishedAt": "2024-02-01T00:00:00Z", "thumbnails": {"medium": {"url": "https://i.ytimg.com/vi/def456/mqdefault.jpg"}}}},
]}


class FakeResp:
    def raise_for_status(self): pass
    def json(self): return FAKE


def test_no_key_disables_youtube(monkeypatch):
    monkeypatch.setattr(settings, "YOUTUBE_API_KEY", "")
    youtube_service._cache.clear()
    r = youtube_service.search_youtube("Biology")
    assert r == {"enabled": False, "videos": []}


def test_with_key_parses_real_shape(monkeypatch):
    monkeypatch.setattr(settings, "YOUTUBE_API_KEY", "test-key")
    monkeypatch.setattr(youtube_service.httpx, "get", lambda url, params=None, timeout=None: FakeResp())
    youtube_service._cache.clear()
    r = youtube_service.search_youtube("Biology")
    assert r["enabled"] is True and len(r["videos"]) == 2
    v = r["videos"][0]
    assert v["url"] == "https://www.youtube.com/watch?v=abc123"
    assert v["title"] == "Biology Full Course & More"  # HTML entities unescaped
    assert v["channel"] == "BioChannel" and v["thumbnail"].endswith("mqdefault.jpg")


def test_endpoint_shape(client, monkeypatch):
    monkeypatch.setattr(settings, "YOUTUBE_API_KEY", "")
    r = client.get("/api/external/youtube", params={"topic": "Biology"})
    assert r.status_code == 200
    body = r.json()
    assert body["topic"] == "Biology" and body["enabled"] is False and body["videos"] == []
