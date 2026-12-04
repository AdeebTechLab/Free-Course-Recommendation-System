"""Recommendation endpoints: generate recommendations and list filters."""
from fastapi import APIRouter

from app.ml.subject_detection import detect_subject
from app.schemas.recommendation import RecommendationRequest
from app.services.recommendation_service import get_recommendations
from app.database.database_operations import get_all_courses

router = APIRouter(prefix="/api/recommendations", tags=["recommendations"])


@router.post("")
def recommend(payload: RecommendationRequest):
    """Recommend courses for a student profile.

    The response also reports the subject auto-detected from the
    student's own words, so the UI can show it and use it as the topic
    for the AI guide / YouTube / platform fallbacks.
    """
    recs = get_recommendations(payload)
    message = (
        "Recommendations generated successfully"
        if recs
        else "No suitable courses found. Try broadening your search."
    )
    detected = detect_subject(
        " ".join(payload.skills or [])
        + " " + (payload.learning_goal or "")
        + " " + (payload.preferred_subject or "")
    )
    return {
        "recommendations": recs,
        "count": len(recs),
        "message": message,
        "results": recs,
        "detected_subject": detected,
    }


@router.get("/filters")
def filters():
    """Distinct platforms, difficulties and subjects present in the catalog."""
    courses = get_all_courses()
    return {
        "platforms": sorted({c.get("platform") for c in courses if c.get("platform")}),
        "difficulties": sorted({c.get("difficulty") for c in courses if c.get("difficulty")}),
        "subjects": sorted({c.get("subject") for c in courses if c.get("subject")}),
    }
