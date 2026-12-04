"""Gemini LLM fallback: an AI study guide for subjects NOT in the catalog.

When a student asks for a subject the ML recommender cannot truly match
(CS, AI, SE, IT, Biology, Business — anything), Gemini generates a study
guide: a short overview, a step-by-step roadmap, key topics, and suggested
well-known free courses.

NO-MISTAKE RULE: the LLM is never allowed to output links. It only names
WHAT to learn; the frontend turns each course title into a search on the
official platform (YouTube / Coursera search pages), so every link a
student clicks is real by construction — an LLM hallucination can never
become a fake URL on screen.

No GEMINI_API_KEY configured -> {"enabled": False} and the UI silently
uses the YouTube / search-link fallbacks instead. Any API or parsing
error -> disabled/empty, never a crash. Answers are cached in memory so
repeated subjects cost no extra quota.
"""
import json
import time

import httpx

from app.config import settings

API_ROOT = "https://generativelanguage.googleapis.com/v1beta/models"
CACHE_TTL_SECONDS = 6 * 60 * 60
_cache = {}

PROMPT = """You are the study-guide engine of LearnSphere AI, a free course recommendation system.
A student wants to learn the subject: "{topic}" (level: {level}).
Reply with ONLY valid JSON, no markdown, no extra text, in exactly this shape:
{{"overview": "2-3 sentence introduction to learning this subject",
  "roadmap": ["step 1", "step 2", "step 3", "step 4", "step 5"],
  "topics": ["key topic 1", "key topic 2", "key topic 3", "key topic 4", "key topic 5", "key topic 6"],
  "courses": [{{"title": "course title", "platform": "YouTube or Coursera or edX or Khan Academy or freeCodeCamp", "subject": "the subject this course teaches", "level": "Beginner or Intermediate or Advanced", "about": "one short line about the course"}}]}}
Rules: suggest exactly 4 courses that are REAL, well-known and free to access. Only include a course if you are confident it actually exists on that platform. Never invent URLs. Keep every text short and simple."""


def _fallback_models():
    # Google retired gemini-2.5-flash / gemini-2.0-flash for NEW API keys
    # (verified live 2026-12-05: HTTP 404 "no longer available to new
    # users"). Current models for new keys: gemini-3.8-flash (full) and
    # gemini-3.5-flash-lite (light). A stale GEMINI_MODEL in .env is tried
    # first but the chain always falls through to the living models.
    primary = settings.GEMINI_MODEL or "gemini-3.8-flash"
    models = [primary]
    for m in ("gemini-3.8-flash", "gemini-3.5-flash-lite"):
        if m not in models:
            models.append(m)
    return models


def _extract_json(text):
    text = (text or "").strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end == -1:
        return None
    try:
        return json.loads(text[start:end + 1])
    except Exception:
        return None


def _clean(data):
    if not isinstance(data, dict):
        return None
    courses = []
    for c in data.get("courses") or []:
        if isinstance(c, dict) and c.get("title"):
            courses.append({
                "title": str(c["title"])[:160],
                "platform": str(c.get("platform") or "YouTube")[:40],
                "subject": str(c.get("subject") or "")[:60],
                "level": str(c.get("level") or "Beginner")[:20],
                "about": str(c.get("about") or "")[:220],
            })
    guide = {
        "overview": str(data.get("overview") or "")[:600],
        "roadmap": [str(s)[:160] for s in (data.get("roadmap") or [])][:6],
        "topics": [str(s)[:60] for s in (data.get("topics") or [])][:8],
        "courses": courses[:4],
    }
    return guide if (guide["overview"] or guide["courses"]) else None


def get_ai_guide(topic, level="Beginner"):
    key = settings.GEMINI_API_KEY
    if not key:
        return {"enabled": False, "guide": None}
    cache_key = f"{topic.strip().lower()}|{level}"
    hit = _cache.get(cache_key)
    if hit and time.time() - hit[0] < CACHE_TTL_SECONDS:
        return {"enabled": True, "guide": hit[1]}
    guide = None
    for model in _fallback_models():
        config = {"temperature": 0.4, "maxOutputTokens": 2048}
        if "2.5" in model:
            config["thinkingConfig"] = {"thinkingBudget": 0}
        body = {"contents": [{"parts": [{"text": PROMPT.format(topic=topic, level=level)}]}],
                "generationConfig": config}
        try:
            resp = httpx.post(f"{API_ROOT}/{model}:generateContent",
                              params={"key": key}, json=body, timeout=30.0)
            if resp.status_code != 200:
                # Log Google's own words (body only — never the URL, it holds the key).
                print(f"[LearnSphere AI] guide {model} HTTP {resp.status_code}: {resp.text[:300]}", flush=True)
                continue
            candidates = resp.json().get("candidates") or []
            if not candidates:
                print(f"[LearnSphere AI] guide {model} no candidates: {str(resp.json().get('promptFeedback'))[:200]}", flush=True)
                continue
            parts = candidates[0].get("content", {}).get("parts", [])
            guide = _clean(_extract_json("".join(p.get("text", "") for p in parts if not p.get("thought"))))
            if guide:
                break
            print(f"[LearnSphere AI] guide {model} unparsable/empty (finishReason={candidates[0].get('finishReason')})", flush=True)
        except Exception as exc:
            print(f"[LearnSphere AI] guide {model} error: {type(exc).__name__}", flush=True)
            continue
    if guide is None:
        return {"enabled": True, "guide": None}
    for course in guide["courses"]:
        if not course.get("subject"):
            course["subject"] = topic.strip()
    if len(_cache) > 200:
        _cache.clear()
    _cache[cache_key] = (time.time(), guide)
    return {"enabled": True, "guide": guide}


CHAT_INSTRUCTION = """You are LearnSphere AI, a friendly expert study tutor inside a free course recommendation platform.
Answer ANY study question the student asks — any subject (computer science, AI, software engineering, IT, biology, chemistry, business, anything) — like a helpful AI teacher.
Rules:
- Use simple, clear English; structure answers with short paragraphs and simple lists using "- " at line starts.
- When the student asks what to learn or for courses, suggest a learning order and name REAL, well-known FREE courses or resources by title and platform (YouTube, Coursera, edX, Khan Academy, freeCodeCamp) — but NEVER write URLs or links.
- If asked something unrelated to study, answer briefly and politely steer back to learning.
- Keep answers focused: usually under 350 words unless the student asks for detail."""


def chat_with_ai(message, history=None):
    """ChatGPT-style multi-turn chat via Gemini. history: [{role, text}]."""
    key = settings.GEMINI_API_KEY
    if not key:
        return {"enabled": False, "reply": ""}
    contents = []
    for h in (history or [])[-10:]:
        role = "model" if h.get("role") == "model" else "user"
        text = str(h.get("text") or "").strip()
        if text:
            contents.append({"role": role, "parts": [{"text": text[:2000]}]})
    contents.append({"role": "user", "parts": [{"text": str(message)[:2000]}]})
    for model in _fallback_models():
        config = {"temperature": 0.6, "maxOutputTokens": 2048}
        if "2.5" in model:
            # gemini-2.5 thinks before answering; without this cap the
            # thinking can consume the whole token budget and the visible
            # reply comes back EMPTY (the "Sorry, I could not answer" bug).
            config["thinkingConfig"] = {"thinkingBudget": 0}
        body = {"systemInstruction": {"parts": [{"text": CHAT_INSTRUCTION}]},
                "contents": contents,
                "generationConfig": config}
        try:
            resp = httpx.post(f"{API_ROOT}/{model}:generateContent",
                              params={"key": key}, json=body, timeout=45.0)
            if resp.status_code != 200:
                # Log Google's own words (body only — never the URL, it holds the key).
                print(f"[LearnSphere AI] chat {model} HTTP {resp.status_code}: {resp.text[:300]}", flush=True)
                continue
            candidates = resp.json().get("candidates") or []
            if not candidates:
                print(f"[LearnSphere AI] chat {model} no candidates: {str(resp.json().get('promptFeedback'))[:200]}", flush=True)
                continue
            parts = candidates[0].get("content", {}).get("parts", [])
            # Join only real answer parts — never the model's thought parts.
            reply = "".join(p.get("text", "") for p in parts if not p.get("thought")).strip()
            if reply:
                return {"enabled": True, "reply": reply[:6000]}
            print(f"[LearnSphere AI] chat {model} empty reply (finishReason={candidates[0].get('finishReason')})", flush=True)
        except Exception as exc:
            print(f"[LearnSphere AI] chat {model} error: {type(exc).__name__}", flush=True)
            continue
    # Never return an empty reply: the UI reads "" as a total failure.
    return {"enabled": True,
            "reply": "I could not generate an answer for that just now. Please try asking in a slightly different way."}
