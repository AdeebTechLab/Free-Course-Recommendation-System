from app.ml.recommender import recommend_courses
from app.ml.subject_detection import detect_subject, CATALOG_SUBJECTS
from app.database.models import serialize_course
def get_recommendations(req):
    pref=(req.preferred_subject or "").strip()
    if pref in ("", "Other"):
        detected=detect_subject(" ".join(req.skills or []) + " " + (req.learning_goal or ""))
        if detected in CATALOG_SUBJECTS:
            pref=detected
    raw=recommend_courses(skills=req.skills, learning_goal=req.learning_goal, experience_level=req.experience_level, preferred_subject=pref, platform=getattr(req,"platform",None), difficulty=getattr(req,"difficulty",None), top_n=req.top_n, subject=getattr(req,"subject",None))
    out=[]
    for r in raw:
        item={k:r.get(k,"") for k in ["title","platform","subject","description","tags","difficulty","url","price_type","course_id"]}
        # id handling
        item["id"]=str(r.get("id") or r.get("course_id") or "")
        item["similarity_score"]=r.get("similarity_score",0); item["similarity_percentage"]=r.get("similarity_percentage",0); item["score"]=r.get("similarity_score",0)
        out.append(item)
    return out
