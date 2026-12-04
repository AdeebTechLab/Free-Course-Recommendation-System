import os, csv
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database.connection import initialize_database, get_database
from app.database import database_operations as ops
from app.ml.model_manager import rebuild_recommendation_model
from app.authentication.security import hash_password
from app.routes import auth, recommendations, courses, admin, analytics, external
app=FastAPI(title="LearnSphere AI — Personalized Free Course Recommendation System", version="1.0.0")
origins=[settings.FRONTEND_URL, "http://localhost:5173","http://localhost:3000"] if settings.FRONTEND_URL else ["*"]
app.add_middleware(CORSMiddleware, allow_origins=list(dict.fromkeys(origins)), allow_origin_regex=r"^http://(localhost|127\.0\.0\.1|192\.168\.\d{1,3}\.\d{1,3})(:\d+)?$", allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(auth.router); app.include_router(recommendations.router); app.include_router(courses.router); app.include_router(admin.router); app.include_router(analytics.router); app.include_router(external.router)
@app.get("/health")
def health(): return {"status":"ok","service":"course-recommendation-backend"}
@app.get("/")
def root(): return {"message":"LearnSphere AI API","docs":"/docs"}
def bootstrap_admin():
    if not settings.ADMIN_INITIAL_PASSWORD: return
    db=get_database()
    if db.admin_users.find_one({"username": settings.ADMIN_USERNAME}): return
    db.admin_users.insert_one({"username": settings.ADMIN_USERNAME, "password_hash": hash_password(settings.ADMIN_INITIAL_PASSWORD), "is_active": True, "created_at": "2026-01-01T00:00:00Z"})
def seed_courses():
    db=get_database()
    if db.courses.count_documents({})>0: return
    csv_path=Path(__file__).resolve().parents[2]/"dataset"/"free_courses.csv"
    if not csv_path.exists(): csv_path=Path(__file__).resolve().parents[1].parent/"dataset"/"free_courses.csv"
    if not csv_path.exists(): return
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader=csv.DictReader(f); rows=[]
        for r in reader:
            rows.append({"course_id": r.get("course_id"),"title":r.get("title"),"platform":r.get("platform"),"subject":r.get("subject"),"description":r.get("description"),"tags":r.get("tags"),"difficulty":r.get("difficulty"),"url":r.get("url"),"price_type":r.get("price_type") or "Free"})
    if rows:
        try: ops.bulk_import_courses(rows, mode="merge")
        except Exception: pass
@app.on_event("startup")
def on_startup():
    initialize_database(); bootstrap_admin(); seed_courses(); rebuild_recommendation_model()
