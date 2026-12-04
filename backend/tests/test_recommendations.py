def test_health(client): assert client.get("/health").status_code==200
def test_filters(client):
    r=client.get("/api/recommendations/filters"); assert r.status_code==200; assert "platforms" in r.json()
def test_recommend_top5(client):
    r=client.post("/api/recommendations", json={"skills":["Python","Pandas"],"learning_goal":"learn machine learning and data science python","experience_level":"Beginner","preferred_subject":"Data Science","top_n":5})
    assert r.status_code==200; data=r.json(); assert data["count"]<=5
    if data["count"]: assert "similarity_percentage" in data["recommendations"][0]
def test_top10(client):
    r=client.post("/api/recommendations", json={"skills":["Python"],"learning_goal":"learn python programming","experience_level":"Beginner","preferred_subject":"Python","top_n":10})
    assert r.status_code==200; assert r.json()["count"]<=10
def test_difficulty_filter(client):
    r=client.post("/api/recommendations", json={"skills":["Python"],"learning_goal":"python","experience_level":"Beginner","preferred_subject":"Python","difficulty":"Beginner","top_n":5})
    assert r.status_code==200
    for c in r.json()["recommendations"]: assert c["difficulty"]=="Beginner"
def test_empty(client):
    r=client.post("/api/recommendations", json={"skills":["zzzqqq"],"learning_goal":"zzzqqq unknown","experience_level":"Beginner","preferred_subject":"Other","top_n":5})
    assert r.status_code==200; assert r.json()["count"]==0
