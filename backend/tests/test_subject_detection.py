from app.ml.subject_detection import detect_subject


def test_detects_operating_systems_and_abbreviation():
    assert detect_subject("operating system kernel processes") == "Operating Systems"
    assert detect_subject("i want learn basic to advance os") == "Operating Systems"


def test_detects_other_fields():
    assert detect_subject("compiler construction parsing") == "Compiler Construction"
    assert detect_subject("learn biology and genetics") == "Biology"
    assert detect_subject("python programming") in ("Python", "Programming")
    assert detect_subject("zzzqqq unknown words") == ""


def test_endpoint_reports_detected_subject(client):
    r = client.post("/api/recommendations", json={"skills": ["operating system"], "learning_goal": "learn operating systems", "experience_level": "Beginner", "preferred_subject": "Other", "top_n": 5})
    assert r.status_code == 200
    assert r.json()["detected_subject"] == "Operating Systems"


def test_new_course_findable_at_other_levels(client, auth_headers):
    payload = {"title": "Zebra Networks Basics", "platform": "Kaggle", "subject": "Computer Networks", "description": "zebraq networking basics tcp routing", "tags": "zebraq, networking", "difficulty": "Beginner", "url": "https://example.com/zebra-networks-unique", "price_type": "Free"}
    assert client.post("/api/admin/courses", json=payload, headers=auth_headers).status_code == 201
    r = client.post("/api/recommendations", json={"skills": ["zebraq"], "learning_goal": "learn zebraq networking", "experience_level": "Advanced", "preferred_subject": "Other", "top_n": 10})
    titles = [c["title"] for c in r.json()["recommendations"]]
    assert "Zebra Networks Basics" in titles  # soft level: never hidden
