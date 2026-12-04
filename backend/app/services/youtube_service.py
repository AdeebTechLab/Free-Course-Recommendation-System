"""YouTube Data API v3 integration.

Fetches real, current video lessons for ANY topic (e.g. Biology) so subjects
that are not in the course catalog still get genuine material inside the site.

Design rules:
- The API key lives only in the backend environment (YOUTUBE_API_KEY) and is
  never exposed to the frontend.
- No key configured -> {"enabled": False} and the UI falls back to the
  official platform search links. Any API error -> empty list, never a crash.
- Results are cached in memory for 6 hours: a YouTube search costs 100 quota
  units and the free daily quota is 10,000, so caching keeps us far from the
  limit for a class-size audience.
"""
import html
import time

import httpx

from app.config import settings

SEARCH_URL = "https://www.googleapis.com/youtube/v3/search"
CACHE_TTL_SECONDS = 6 * 60 * 60
_cache = {}


def _parse_items(data):
    videos = []
    for item in data.get("items", []):
        vid = (item.get("id") or {}).get("videoId")
        snip = item.get("snippet") or {}
        if not vid or not snip.get("title"):
            continue
        if "#shorts" in snip["title"].lower() or "#short" in snip["title"].lower():
            continue
        thumbs = snip.get("thumbnails") or {}
        thumb = ((thumbs.get("medium") or {}).get("url")
                 or (thumbs.get("default") or {}).get("url") or "")
        videos.append({
            "video_id": vid,
            "title": html.unescape(snip["title"]),
            "channel": html.unescape(snip.get("channelTitle", "")),
            "thumbnail": thumb,
            "url": f"https://www.youtube.com/watch?v={vid}",
            "published_at": snip.get("publishedAt", ""),
        })
    return videos


def search_youtube(topic, max_results=6):
    key = settings.YOUTUBE_API_KEY
    if not key:
        return {"enabled": False, "videos": []}
    cache_key = f"{topic.strip().lower()}|{max_results}"
    hit = _cache.get(cache_key)
    if hit and time.time() - hit[0] < CACHE_TTL_SECONDS:
        return {"enabled": True, "videos": hit[1]}
    try:
        resp = httpx.get(SEARCH_URL, params={
            "part": "snippet",
            "q": f"{topic} full course tutorial",
            "type": "video",
            "videoEmbeddable": "true",
            "videoDuration": "long",
            "safeSearch": "moderate",
            "relevanceLanguage": "en",
            "maxResults": max_results,
            "key": key,
        }, timeout=10.0)
        resp.raise_for_status()
        videos = _parse_items(resp.json())
    except Exception:
        return {"enabled": True, "videos": []}
    if len(_cache) > 200:
        _cache.clear()
    _cache[cache_key] = (time.time(), videos)
    return {"enabled": True, "videos": videos}
