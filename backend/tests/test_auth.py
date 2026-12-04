def test_valid_login(client):
    r=client.post("/api/auth/login", json={"username":"admin","password":"Admin123!"}); assert r.status_code==200; assert "access_token" in r.json()
def test_invalid_login(client):
    r=client.post("/api/auth/login", json={"username":"admin","password":"wrong"}); assert r.status_code==401
def test_me(client, auth_headers):
    r=client.get("/api/auth/me", headers=auth_headers); assert r.status_code==200; assert r.json()["username"]=="admin"
def test_unauthorized(client):
    assert client.get("/api/admin/analytics").status_code in (401,403)
    assert client.get("/api/admin/courses").status_code in (401,403)
def test_logout(client, auth_headers):
    assert client.post("/api/auth/logout", headers=auth_headers).status_code==200
