from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError
from app.authentication.security import decode_token
from app.database.connection import get_database
bearer=HTTPBearer(auto_error=False)
def get_current_admin(credentials: HTTPAuthorizationCredentials = Depends(bearer)):
    if credentials is None: raise HTTPException(status_code=401, detail="Not authenticated")
    try: payload=decode_token(credentials.credentials)
    except JWTError: raise HTTPException(status_code=401, detail="Invalid or expired token")
    username=payload.get("sub")
    if not username: raise HTTPException(status_code=401, detail="Invalid token")
    db=get_database(); user=db.admin_users.find_one({"username":username})
    if not user: raise HTTPException(status_code=401, detail="User not found")
    return user
