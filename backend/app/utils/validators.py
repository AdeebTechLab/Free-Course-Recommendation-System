from urllib.parse import urlparse
VALID_DIFFICULTIES={"Beginner","Intermediate","Advanced"}
def validate_url(url):
    if not url or not isinstance(url,str): return False
    p=urlparse(url.strip())
    return p.scheme in ("http","https") and bool(p.netloc)
def validate_difficulty(v): return v in VALID_DIFFICULTIES
def normalize_difficulty(v):
    from app.ml.preprocessing import normalize_difficulty as nd
    return nd(v)
