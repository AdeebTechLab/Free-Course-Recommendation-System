import pandas as pd
from app.ml.preprocessing import clean_text, preprocess_courses, combine_course_fields, build_user_profile
def test_clean_text():
    assert clean_text("  Hello, Python!  ") == "hello python"
    assert clean_text(None)==""
    assert clean_text("")==""
def test_missing_and_empty():
    df=pd.DataFrame([{"title":"Python","description":None,"tags":None,"subject":"Python","platform":"Kaggle","difficulty":"beginner","url":"https://example.com/a","price_type":"Free"}])
    out=preprocess_courses(df); assert len(out)==1; assert out.iloc[0]["combined_text"]
def test_duplicates():
    rows=[{"title":"A","description":"x","tags":"python","subject":"Python","platform":"Kaggle","difficulty":"Beginner","url":"https://example.com/a","price_type":"Free"}]*2
    assert len(preprocess_courses(pd.DataFrame(rows)))==1
def test_combine():
    txt=combine_course_fields({"title":"Python for Data Science","description":"Learn Python","tags":"Python, Pandas","subject":"Data Science"})
    assert "python" in txt and "pandas" in txt
def test_build_profile():
    p=build_user_profile(["Python","Pandas"],"I want machine learning","Beginner","Artificial Intelligence")
    assert "python" in p and "machine learning" in p
