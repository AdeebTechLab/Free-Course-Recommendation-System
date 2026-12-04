import os
os.environ["MONGODB_URL"]="mongomock://localhost"
os.environ["MONGODB_DB_NAME"]="course_recommendation_test"
os.environ["JWT_SECRET_KEY"]="test-secret-key-for-tests-1234567890"
os.environ["JWT_ALGORITHM"]="HS256"
os.environ["ACCESS_TOKEN_EXPIRE_MINUTES"]="30"
os.environ["FRONTEND_URL"]="http://localhost:5173"
os.environ["ADMIN_USERNAME"]="admin"
os.environ["ADMIN_INITIAL_PASSWORD"]="Admin123!"
import pytest
from fastapi.testclient import TestClient
@pytest.fixture(scope="session")
def client():
    from app.main import app
    with TestClient(app) as c:
        yield c
@pytest.fixture(scope="session")
def auth_headers(client):
    r=client.post("/api/auth/login", json={"username":"admin","password":"Admin123!"})
    assert r.status_code==200, r.text
    token=r.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}
