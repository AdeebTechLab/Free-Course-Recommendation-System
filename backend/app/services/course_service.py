"""Course catalog reads: filtering, searching and pagination."""
from app.database import database_operations as ops
from app.database.models import serialize_course

SEARCH_FIELDS = ["title", "description", "tags", "subject"]


def _matches(course, platform, difficulty, subject, search):
    if platform and (course.get("platform") or "").lower() != platform.lower():
        return False
    if difficulty and (course.get("difficulty") or "").lower() != difficulty.lower():
        return False
    if subject and (course.get("subject") or "").lower() != subject.lower():
        return False
    if search:
        haystack = " ".join(str(course.get(k, "")) for k in SEARCH_FIELDS).lower()
        if search.lower() not in haystack:
            return False
    return True


def list_courses(platform=None, difficulty=None, subject=None, search=None, skip=0, limit=100):
    """Return (page_of_courses, total_matching) after filters are applied."""
    matched = [
        serialize_course(course)
        for course in ops.get_all_courses()
        if _matches(course, platform, difficulty, subject, search)
    ]
    return matched[skip:skip + limit], len(matched)


def get_course(course_id):
    """Return one serialized course, or None when it does not exist."""
    doc = ops.get_course_by_id(course_id)
    return serialize_course(doc) if doc else None
