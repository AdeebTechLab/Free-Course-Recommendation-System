def test_list_courses(client):
    r=client.get("/api/courses"); assert r.status_code==200; assert r.json()["total"]>=10
def test_filter_platform(client):
    r=client.get("/api/courses", params={"platform":"Kaggle"}); assert r.status_code==200
    for c in r.json()["courses"]: assert c["platform"]=="Kaggle"
def test_search(client):
    r=client.get("/api/courses", params={"search":"Python"}); assert r.status_code==200; assert r.json()["total"]>=1
def test_get_one(client):
    lst=client.get("/api/courses").json()["courses"]; cid=lst[0]["id"]
    r=client.get(f"/api/courses/{cid}"); assert r.status_code==200
def test_admin_crud(client, auth_headers):
    payload={"title":"Test Unique Course XYZ","platform":"Kaggle","subject":"Python","description":"Learn python testing xyz","tags":"Python, Testing","difficulty":"Beginner","url":"https://www.kaggle.com/learn/python-test-xyz-unique","price_type":"Free"}
    r=client.post("/api/admin/courses", json=payload, headers=auth_headers); assert r.status_code==201, r.text
    cid=r.json()["id"]
    # duplicate prevention
    assert client.post("/api/admin/courses", json=payload, headers=auth_headers).status_code==400
    r2=client.put(f"/api/admin/courses/{cid}", json={"title":"Test Unique Course XYZ Updated"}, headers=auth_headers); assert r2.status_code==200
    assert client.delete(f"/api/admin/courses/{cid}", headers=auth_headers).status_code==200
def test_analytics(client, auth_headers):
    r=client.get("/api/admin/analytics", headers=auth_headers); assert r.status_code==200; assert r.json()["total_courses"]>=10
def test_export(client, auth_headers):
    r=client.get("/api/admin/courses/export", headers=auth_headers); assert r.status_code==200; assert "title" in r.text
