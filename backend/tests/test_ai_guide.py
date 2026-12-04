from app.config import settings
from app.services import ai_service


FAKE_GEMINI = {"candidates": [{"content": {"parts": [{"text": '```json\n{"overview": "Biology is the study of life.", "roadmap": ["Cells", "Genetics"], "topics": ["Cells", "DNA"], "courses": [{"title": "Biology Full Course", "platform": "YouTube", "level": "Beginner", "about": "Complete basics."}]}\n```'}]}}]}


class FakeResp:
    status_code = 200
    text = ''
    def raise_for_status(self): pass
    def json(self): return FAKE_GEMINI


def test_no_key_disables_ai_guide(monkeypatch):
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "")
    ai_service._cache.clear()
    assert ai_service.get_ai_guide("Biology") == {"enabled": False, "guide": None}


def test_parses_fenced_json(monkeypatch):
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(ai_service.httpx, "post", lambda url, params=None, json=None, timeout=None: FakeResp())
    ai_service._cache.clear()
    r = ai_service.get_ai_guide("Biology")
    assert r["enabled"] is True
    g = r["guide"]
    assert g["overview"].startswith("Biology is") and g["roadmap"] == ["Cells", "Genetics"]
    assert g["courses"][0]["title"] == "Biology Full Course" and "url" not in g["courses"][0]


def test_endpoint_shape(client, monkeypatch):
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "")
    r = client.get("/api/external/ai-guide", params={"topic": "Biology"})
    assert r.status_code == 200
    body = r.json()
    assert body["topic"] == "Biology" and body["enabled"] is False and body["guide"] is None


FAKE_GEMINI_SUBJECTS = {"candidates": [{"content": {"parts": [{"text": '{"overview": "o", "roadmap": [], "topics": [], "courses": [{"title": "A", "platform": "YouTube", "subject": "Genetics", "level": "Beginner", "about": "x"}, {"title": "B", "platform": "Coursera", "level": "Beginner", "about": "y"}]}'}]}}]}


class FakeRespSubjects:
    status_code = 200
    text = ''
    def raise_for_status(self): pass
    def json(self): return FAKE_GEMINI_SUBJECTS


def test_ai_courses_carry_subject(monkeypatch):
    """LLM-suggested courses must show a subject: the model's own when it
    gives one, otherwise the searched topic fills the gap."""
    monkeypatch.setattr(settings, "GEMINI_API_KEY", "test-key")
    monkeypatch.setattr(ai_service.httpx, "post", lambda url, params=None, json=None, timeout=None: FakeRespSubjects())
    ai_service._cache.clear()
    g = ai_service.get_ai_guide("Biology")["guide"]
    assert g["courses"][0]["subject"] == "Genetics"
    assert g["courses"][1]["subject"] == "Biology"
