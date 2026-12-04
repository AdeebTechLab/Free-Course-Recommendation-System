from app.database import database_operations as ops
from app.database.models import serialize_course
def list_courses(platform=None,difficulty=None,subject=None,search=None,skip=0,limit=100):
    courses=ops.get_all_courses(); out=[]
    for c in courses:
        if platform and c.get("platform","").lower()!=platform.lower(): continue
        if difficulty and c.get("difficulty","").lower()!=difficulty.lower(): continue
        if subject and c.get("subject","").lower()!=subject.lower(): continue
        if search:
            hay=" ".join([str(c.get(k,"")) for k in ["title","description","tags","subject"]]).lower()
            if search.lower() not in hay: continue
        out.append(serialize_course(c))
    total=len(out); return out[skip:skip+limit], total
def get_course(course_id):
    doc=ops.get_course_by_id(course_id); return serialize_course(doc) if doc else None
