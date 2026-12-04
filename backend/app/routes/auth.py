from fastapi import APIRouter, HTTPException, Depends
from app.schemas.user import LoginRequest, TokenResponse, UserResponse
from app.database.connection import get_database
from app.authentication.security import verify_password, create_access_token
from app.authentication.dependencies import get_current_admin
from app.database.models import serialize_user
router=APIRouter(prefix="/api/auth", tags=["auth"])
@router.post("/login", response_model=TokenResponse)
def login(payload: LoginRequest):
    db=get_database(); user=db.admin_users.find_one({"username": payload.username})
    if not user or not verify_password(payload.password, user.get("password_hash","")):
        raise HTTPException(status_code=401, detail="Invalid username or password")
    token=create_access_token({"sub": user["username"]})
    return {"access_token": token, "token_type":"bearer", "username": user["username"]}
@router.get("/me")
def me(current=Depends(get_current_admin)):
    return serialize_user(current)
@router.post("/logout")
def logout(current=Depends(get_current_admin)):
    return {"message":"Logged out successfully"}
