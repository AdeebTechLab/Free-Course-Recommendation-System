from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from app.config import settings
ph=PasswordHasher()
def hash_password(p): return ph.hash(p)
def verify_password(plain, hashed):
    try: ph.verify(hashed, plain); return True
    except Exception: return False
def create_access_token(data, expires_delta=None):
    to_encode=dict(data); exp=datetime.now(timezone.utc)+(expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)); to_encode.update({"exp":exp}); return jwt.encode(to_encode, settings.JWT_SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
def decode_token(token):
    return jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
