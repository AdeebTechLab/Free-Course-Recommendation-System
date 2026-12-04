from app.config import settings
from app.services import ai_service


FAKE_CHAT = {"candidates": [{"content": {"parts": [{"text": "Biology is the study of life. Start with cells."}]}}]}


class FakeResp:
    def raise_for_status(self): pass
    def json(self): return FAKE_CHAT


def test_chat_no_key_disabled(monkeypatch):
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "")
    assert ai_service.chat_with_ai("what is biology") == {"enabled": False, "reply": ""}


def test_chat_returns_reply(monkeypatch):
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(ai_service.httpx, "post", lambda url, params=None, json=None, timeout=None: FakeResp())
    r = ai_service.chat_with_ai("what is biology")
    assert r["enabled"] is True and "study of life" in r["reply"]


def test_chat_endpoint_shape(client, monkeypatch):
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "")
    r = client.post("/api/external/chat", json={"message": "hello", "history": []})
    assert r.status_code == 200 and r.json() == {"enabled": False, "reply": ""}
