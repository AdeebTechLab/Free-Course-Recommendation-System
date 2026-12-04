from fastapi import APIRouter, Query
from app.services.youtube_service import search_youtube

router = APIRouter(prefix="/api/external", tags=["external"])


@router.get("/youtube")
def youtube(topic: str = Query(..., min_length=2, max_length=120), max_results: int = Query(6, ge=1, le=12)):
    result = search_youtube(topic, max_results=max_results)
    return {"topic": topic, **result}


from app.services.ai_service import get_ai_guide


@router.get("/ai-guide")
def ai_guide(topic: str = Query(..., min_length=2, max_length=120), level: str = Query("Beginner", max_length=20)):
    result = get_ai_guide(topic, level=level)
    return {"topic": topic, **result}


from pydantic import BaseModel, Field
from typing import List
from app.services.ai_service import chat_with_ai


class ChatMessage(BaseModel):
    role: str = "user"
    text: str = Field(default="", max_length=2000)


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    history: List[ChatMessage] = Field(default_factory=list, max_length=20)


@router.post("/chat")
def chat(payload: ChatRequest):
    result = chat_with_ai(payload.message, history=[h.model_dump() for h in payload.history])
    return result
