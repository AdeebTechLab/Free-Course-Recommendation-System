"""Public course catalog endpoints (list + single course)."""
from fastapi import APIRouter, HTTPException, Query

from app.services.course_service import get_course, list_courses

router = APIRouter(prefix="/api/courses", tags=["courses"])


@router.get("")
def get_courses(platform: str = None, difficulty: str = None, subject: str = None,
                search: str = None, skip: int = 0, limit: int = Query(100, le=500)):
    items, total = list_courses(
        platform=platform, difficulty=difficulty, subject=subject,
        search=search, skip=skip, limit=limit,
    )
    return {"courses": items, "total": total, "count": len(items)}


@router.get("/{course_id}")
def get_one(course_id: str):
    course = get_course(course_id)
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course
