from pydantic import BaseModel
from typing import Optional
class LoginRequest(BaseModel):
    username: str; password: str
class TokenResponse(BaseModel):
    access_token: str; token_type: str="bearer"; username: str
class UserResponse(BaseModel):
    id: Optional[str]=None; username: str; is_active: bool=True
