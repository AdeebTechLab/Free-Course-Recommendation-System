from app.config import settings
from app.services import ai_service


FAKE_CHAT = {"candidates": [{"content": {"parts": [{"text": "Biology is the study of life. Start with cells."}]}}]}


class FakeResp:
    status_code = 200
    text = ''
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

def test_chat_never_returns_empty_reply(monkeypatch):
    """Regression: gemini-2.5 'thinking' can eat the whole token budget and
    return only thought parts / empty text. The service must then fall back
    to the next model, and must NEVER return an empty reply."""
    import app.services.ai_service as svc

    class FakeResp:
        def __init__(self, payload): self._p = payload
        status_code = 200
        text = ''
        def raise_for_status(self): pass
        def json(self): return self._p

    calls = {"n": 0}
    def fake_post(url, params=None, json=None, timeout=None):
        calls["n"] += 1
        if calls["n"] == 1:  # first model: only thought parts, no answer
            return FakeResp({"candidates": [{"content": {"parts": [{"text": "thinking...", "thought": True}]}}]})
        return FakeResp({"candidates": [{"content": {"parts": [{"text": "Real answer."}]}}]})
    monkeypatch.setattr(svc.settings, "GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(svc.httpx, "post", fake_post)
    out = svc.chat_with_ai("hello", [])
    assert out["enabled"] is True and out["reply"] == "Real answer."

    def empty_post(url, params=None, json=None, timeout=None):
        return FakeResp({"candidates": [{"content": {"parts": []}}]})
    monkeypatch.setattr(svc.httpx, "post", empty_post)
    out2 = svc.chat_with_ai("hello", [])
    assert out2["enabled"] is True and out2["reply"].strip() != ""
