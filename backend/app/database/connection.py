import os
from app.config import settings
_client=None
_db=None
def get_client():
    global _client
    if _client is None:
        url=settings.MONGODB_URL
        if url.startswith("mongomock://"):
            import mongomock
            _client=mongomock.MongoClient()
        else:
            from pymongo import MongoClient
            _client=MongoClient(url)
    return _client
def get_database():
    global _db
    if _db is None:
        _db=get_client()[settings.MONGODB_DB_NAME]
    return _db
def initialize_database():
    db=get_database()
    # unique indexes; mongomock supports create_index
    try: db.courses.create_index("url", unique=True)
    except Exception: pass
    try: db.admin_users.create_index("username", unique=True)
    except Exception: pass
    for f in ["platform","subject","difficulty"]:
        try: db.courses.create_index(f)
        except Exception: pass
    return db
def reset_client():
    global _client,_db
    _client=None; _db=None
