from fastapi import APIRouter, Depends
from app.authentication.dependencies import get_current_admin
from app.database.database_operations import get_course_statistics
router=APIRouter(prefix="/api/admin", tags=["analytics"])
@router.get("/analytics")
def analytics(current=Depends(get_current_admin)):
    return get_course_statistics()
