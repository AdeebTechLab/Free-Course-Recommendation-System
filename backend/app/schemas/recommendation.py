from pydantic import BaseModel
from typing import List, Optional
class RecommendationRequest(BaseModel):
    skills: List[str]=[]; learning_goal: str=""; experience_level: str="Beginner"; preferred_subject: str=""; platform: Optional[str]=None; difficulty: Optional[str]=None; subject: Optional[str]=None; top_n: int=5
class RecommendedCourse(BaseModel):
    title: str; platform: str=""; subject: str=""; description: str=""; tags: str=""; difficulty: str=""; url: str=""; price_type: str="Free"; similarity_score: float=0; similarity_percentage: float=0
    class Config: extra="allow"
class RecommendationResponse(BaseModel):
    recommendations: List[dict]; count: int; message: str=""
