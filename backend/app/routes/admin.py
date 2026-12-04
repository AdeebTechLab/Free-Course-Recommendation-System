import csv, io
from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from app.authentication.dependencies import get_current_admin
from app.schemas.course import CourseCreate, CourseUpdate
from app.database import database_operations as ops
from app.database.models import serialize_course
from app.ml.model_manager import rebuild_recommendation_model
from app.utils.validators import validate_url, validate_difficulty
from app.ml.preprocessing import normalize_difficulty, normalize_platform
router=APIRouter(prefix="/api/admin/courses", tags=["admin"])
REQUIRED=["title","platform","subject","description","tags","difficulty","url"]
@router.get("")
def list_admin(current=Depends(get_current_admin), search: str=None, platform: str=None, difficulty: str=None, subject: str=None):
    courses=ops.get_all_courses(); out=[]
    for c in courses:
        if platform and c.get("platform","").lower()!=platform.lower(): continue
        if difficulty and c.get("difficulty","").lower()!=difficulty.lower(): continue
        if subject and c.get("subject","").lower()!=subject.lower(): continue
        if search and search.lower() not in c.get("title","").lower(): continue
        out.append(serialize_course(c))
    return {"courses": out, "total": len(out)}
@router.post("", status_code=201)
def create(payload: CourseCreate, current=Depends(get_current_admin)):
    data=payload.model_dump(exclude_none=True)
    if ops.get_database().courses.find_one({"url": data["url"]}): raise HTTPException(status_code=400, detail="Duplicate course URL")
    try: doc=ops.add_course(data)
    except ValueError as e: raise HTTPException(status_code=400, detail=str(e))
    rebuild_recommendation_model()
    return serialize_course(doc)
@router.put("/{course_id}")
def update(course_id: str, payload: CourseUpdate, current=Depends(get_current_admin)):
    data={k:v for k,v in payload.model_dump().items() if v is not None}
    if not data: raise HTTPException(status_code=400, detail="No fields to update")
    try: doc=ops.update_course(course_id, data)
    except ValueError as e: raise HTTPException(status_code=400, detail=str(e))
    if not doc: raise HTTPException(status_code=404, detail="Course not found")
    rebuild_recommendation_model(); return serialize_course(doc)
@router.delete("/{course_id}")
def delete(course_id: str, current=Depends(get_current_admin)):
    if not ops.delete_course(course_id): raise HTTPException(status_code=404, detail="Course not found")
    rebuild_recommendation_model(); return {"message":"Course deleted successfully"}
@router.post("/upload")
async def upload(file: UploadFile = File(...), mode: str = Form("merge"), current=Depends(get_current_admin)):
    if not file.filename.lower().endswith(".csv"): raise HTTPException(status_code=400, detail="Only CSV files are allowed")
    content=await file.read()
    if len(content)>5*1024*1024: raise HTTPException(status_code=400, detail="File too large")
    try: text=content.decode("utf-8-sig")
    except Exception: raise HTTPException(status_code=400, detail="Invalid file encoding")
    reader=csv.DictReader(io.StringIO(text))
    if not reader.fieldnames: raise HTTPException(status_code=400, detail="CSV has no header")
    missing=[c for c in REQUIRED if c not in reader.fieldnames]
    if missing: raise HTTPException(status_code=400, detail=f"Missing required columns: {missing}")
    if mode not in ("merge","replace"): raise HTTPException(status_code=400, detail="mode must be merge or replace")
    rows=[]; errors=[]; seen=set()
    existing_urls={c.get("url") for c in ops.get_all_courses()} if mode=="merge" else set()
    for i,row in enumerate(reader, start=2):
        title=(row.get("title") or "").strip(); url=(row.get("url") or "").strip()
        if not title or not url: errors.append(f"Row {i}: missing title or url"); continue
        if not validate_url(url): errors.append(f"Row {i}: invalid URL"); continue
        diff=normalize_difficulty(row.get("difficulty") or "Beginner")
        if diff not in ("Beginner","Intermediate","Advanced"): errors.append(f"Row {i}: invalid difficulty"); continue
        if url in seen: errors.append(f"Row {i}: duplicate URL in file"); continue
        if mode=="merge" and url in existing_urls: errors.append(f"Row {i}: duplicate URL already exists"); continue
        seen.add(url)
        rows.append({"course_id":(row.get("course_id") or "").strip() or None,"title":title,"platform":normalize_platform(row.get("platform") or ""),"subject":(row.get("subject") or "").strip(),"description":(row.get("description") or "").strip(),"tags":(row.get("tags") or "").strip(),"difficulty":diff,"url":url,"price_type":(row.get("price_type") or "Free").strip() or "Free"})
    if not rows and errors: return {"inserted":0,"skipped":len(errors),"duplicates":0,"errors":errors,"total_rows":len(errors),"message":"No valid rows to import"}
    # Validate fully before deleting anything - replace only now
    stats=ops.bulk_import_courses(rows, mode=mode)
    # duplicates counted as skipped rows in file-level validation for merge
    stats["errors"]=errors+stats.get("errors",[])
    stats["total_rows"]=len(rows)+len(errors)
    rebuild_recommendation_model()
    return {**stats, "message":"Import completed"}
@router.get("/export")
def export(current=Depends(get_current_admin)):
    courses=ops.get_all_courses()
    out=io.StringIO(); w=csv.DictWriter(out, fieldnames=["course_id","title","platform","subject","description","tags","difficulty","url","price_type"]); w.writeheader()
    for c in courses: w.writerow({k:c.get(k,"") for k in ["course_id","title","platform","subject","description","tags","difficulty","url","price_type"]})
    out.seek(0)
    return StreamingResponse(iter([out.getvalue()]), media_type="text/csv", headers={"Content-Disposition":"attachment; filename=courses.csv"})
