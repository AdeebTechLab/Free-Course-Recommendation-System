from fastapi import APIRouter
from app.schemas.recommendation import RecommendationRequest
from app.services.recommendation_service import get_recommendations
from app.ml.subject_detection import detect_subject
from app.database.database_operations import get_all_courses
router=APIRouter(prefix="/api/recommendations", tags=["recommendations"])
@router.post("")
def recommend(payload: RecommendationRequest):
    recs=get_recommendations(payload)
    msg="Recommendations generated successfully" if recs else "No suitable courses found. Try broadening your search."
    detected=detect_subject(" ".join(payload.skills or []) + " " + (payload.learning_goal or "") + " " + (payload.preferred_subject or ""))
    return {"recommendations": recs, "count": len(recs), "message": msg, "results": recs, "detected_subject": detected}
@router.get("/filters")
def filters():
    courses=get_all_courses()
    return {"platforms": sorted(list({c.get("platform") for c in courses if c.get("platform")})), "difficulties": sorted(list({c.get("difficulty") for c in courses if c.get("difficulty")})), "subjects": sorted(list({c.get("subject") for c in courses if c.get("subject")}))}
