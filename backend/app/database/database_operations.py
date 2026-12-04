from datetime import datetime, timezone
from bson import ObjectId
from pymongo.errors import DuplicateKeyError
from app.database.connection import get_database
def _now(): return datetime.now(timezone.utc).isoformat()
def initialize_database():
    from app.database.connection import initialize_database as init
    return init()
def get_all_courses():
    db=get_database(); return list(db.courses.find({}))
def get_course_by_id(course_id):
    db=get_database()
    doc=None
    try: doc=db.courses.find_one({"_id": ObjectId(course_id)})
    except Exception: pass
    if not doc: doc=db.courses.find_one({"course_id": str(course_id)})
    return doc
def add_course(data):
    db=get_database()
    doc=dict(data); now=_now(); doc.setdefault("created_at",now); doc["updated_at"]=now; doc.setdefault("price_type","Free")
    try:
        res=db.courses.insert_one(doc); doc["_id"]=res.inserted_id; return doc
    except DuplicateKeyError: raise ValueError("Course with this URL already exists")
def update_course(course_id, data):
    db=get_database(); existing=get_course_by_id(course_id)
    if not existing: return None
    upd=dict(data); upd["updated_at"]=_now()
    try: db.courses.update_one({"_id": existing["_id"]}, {"$set": upd})
    except DuplicateKeyError: raise ValueError("Course with this URL already exists")
    return get_course_by_id(str(existing["_id"]))
def delete_course(course_id):
    db=get_database(); existing=get_course_by_id(course_id)
    if not existing: return False
    db.courses.delete_one({"_id": existing["_id"]}); return True
def bulk_import_courses(courses, mode="merge"):
    db=get_database(); stats={"inserted":0,"updated":0,"skipped":0,"duplicates":0,"errors":[]}
    if mode=="replace":
        # caller validated fully before calling; safe to delete
        db.courses.delete_many({})
    for c in courses:
        existing=db.courses.find_one({"url": c.get("url")}) if mode!="replace" else None
        if existing:
            stats["duplicates"]+=1; stats["skipped"]+=1; continue
        try: add_course(c); stats["inserted"]+=1
        except Exception as e: stats["errors"].append(str(e)); stats["skipped"]+=1
    return stats
def get_course_statistics():
    db=get_database()
    total=db.courses.count_documents({})
    def agg(field):
        pipeline=[{"$group":{"_id":f"${field}","count":{"$sum":1}}},{"$sort":{"count":-1}}]
        return { (r["_id"] or "Unknown"): r["count"] for r in db.courses.aggregate(pipeline)}
    by_platform=agg("platform"); by_subject=agg("subject"); by_difficulty=agg("difficulty")
    return {"total_courses":total,"total_free_courses":db.courses.count_documents({"price_type":"Free"}),"total_platforms":len(by_platform),"total_subjects":len(by_subject),"beginner_courses":by_difficulty.get("Beginner",0),"intermediate_courses":by_difficulty.get("Intermediate",0),"advanced_courses":by_difficulty.get("Advanced",0),"courses_by_platform":by_platform,"courses_by_subject":by_subject,"courses_by_difficulty":by_difficulty,"by_platform":by_platform,"by_subject":by_subject,"by_difficulty":by_difficulty}
