"""Service layer between the recommendations route and the ML engine.

Responsibilities:
- If the student left the subject blank or on "Other", replace it with
  the auto-detected subject when that subject exists in the catalog.
- Shape raw engine results into the exact API response fields.
"""
from app.ml.recommender import recommend_courses
from app.ml.subject_detection import CATALOG_SUBJECTS, detect_subject

RESPONSE_FIELDS = [
    "title", "platform", "subject", "description", "tags",
    "difficulty", "url", "price_type", "course_id",
]


def _effective_preferred_subject(req):
    preferred = (req.preferred_subject or "").strip()
    if preferred in ("", "Other"):
        detected = detect_subject(
            " ".join(req.skills or []) + " " + (req.learning_goal or "")
        )
        if detected in CATALOG_SUBJECTS:
            return detected
    return preferred


def get_recommendations(req):
    """Run the engine for a RecommendationRequest and shape the output."""
    raw = recommend_courses(
        skills=req.skills,
        learning_goal=req.learning_goal,
        experience_level=req.experience_level,
        preferred_subject=_effective_preferred_subject(req),
        platform=getattr(req, "platform", None),
        difficulty=getattr(req, "difficulty", None),
        top_n=req.top_n,
        subject=getattr(req, "subject", None),
    )

    recommendations = []
    for result in raw:
        item = {field: result.get(field, "") for field in RESPONSE_FIELDS}
        item["id"] = str(result.get("id") or result.get("course_id") or "")
        item["similarity_score"] = result.get("similarity_score", 0)
        item["similarity_percentage"] = result.get("similarity_percentage", 0)
        item["score"] = result.get("similarity_score", 0)
        recommendations.append(item)
    return recommendations
