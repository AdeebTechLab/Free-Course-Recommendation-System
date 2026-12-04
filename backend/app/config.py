import os
from pathlib import Path
try:
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
except Exception:
    pass
class Settings:
    MONGODB_URL: str = os.getenv("MONGODB_URL") or os.getenv("DATABASE_URL") or "mongodb://localhost:27017"
    DATABASE_URL: str = os.getenv("DATABASE_URL") or os.getenv("MONGODB_URL") or "mongodb://localhost:27017"
    MONGODB_DB_NAME: str = os.getenv("MONGODB_DB_NAME","course_recommendation")
    JWT_SECRET_KEY: str = os.getenv("JWT_SECRET_KEY","change-me-in-production-please-use-long-secret")
    JWT_ALGORITHM: str = os.getenv("JWT_ALGORITHM","HS256")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES","30"))
    FRONTEND_URL: str = os.getenv("FRONTEND_URL","http://localhost:5173")
    ADMIN_USERNAME: str = os.getenv("ADMIN_USERNAME","admin")
    YOUTUBE_API_KEY: str = os.getenv("YOUTUBE_API_KEY","")
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY","")
    GEMINI_MODEL: str = os.getenv("GEMINI_MODEL","gemini-2.5-flash")
    ADMIN_INITIAL_PASSWORD: str = os.getenv("ADMIN_INITIAL_PASSWORD","")
settings = Settings()
