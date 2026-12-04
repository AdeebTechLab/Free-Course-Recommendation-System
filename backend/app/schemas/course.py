from pydantic import BaseModel, field_validator
from typing import Optional
from app.utils.validators import validate_url
class CourseCreate(BaseModel):
    title: str; platform: str; subject: str; description: str=""; tags: str=""; difficulty: str="Beginner"; url: str; price_type: str="Free"; course_id: Optional[str]=None
    @field_validator("url")
    @classmethod
    def check_url(cls,v):
        if not validate_url(v): raise ValueError("Invalid URL")
        return v
    @field_validator("difficulty")
    @classmethod
    def check_diff(cls,v):
        from app.ml.preprocessing import normalize_difficulty
        n=normalize_difficulty(v)
        if n not in ("Beginner","Intermediate","Advanced"): raise ValueError("Invalid difficulty")
        return n
class CourseUpdate(BaseModel):
    title: Optional[str]=None; platform: Optional[str]=None; subject: Optional[str]=None; description: Optional[str]=None; tags: Optional[str]=None; difficulty: Optional[str]=None; url: Optional[str]=None; price_type: Optional[str]=None
    @field_validator("url")
    @classmethod
    def check_url(cls,v):
        if v is not None and not validate_url(v): raise ValueError("Invalid URL")
        return v
class CourseResponse(BaseModel):
    id: str; course_id: Optional[str]=None; title: str; platform: str; subject: str; description: str=""; tags: str=""; difficulty: str; url: str; price_type: str="Free"; created_at: Optional[str]=None; updated_at: Optional[str]=None
