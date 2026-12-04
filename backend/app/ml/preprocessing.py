import re, pandas as pd
PLATFORM_MAP={"freecodecamp":"freeCodeCamp","free code camp":"freeCodeCamp","edx":"edX","coursera":"Coursera","udemy":"Udemy","youtube":"YouTube","kaggle":"Kaggle","google":"Google","microsoft learn":"Microsoft Learn","microsoft":"Microsoft Learn","mit ocw":"MIT OpenCourseWare","khan academy":"Khan Academy","cisco":"Cisco Networking Academy"}
DIFFICULTY_MAP={"beginner":"Beginner","intermediate":"Intermediate","advanced":"Advanced","beginners":"Beginner"}
def clean_text(text):
    if text is None: return ""
    try:
        if pd.isna(text): return ""
    except Exception: pass
    text=str(text).lower()
    text=re.sub(r"[^a-z0-9\s]", " ", text)
    text=re.sub(r"\s+", " ", text).strip()
    return text
def normalize_platform(v):
    if v is None: return ""
    s=str(v).strip()
    return PLATFORM_MAP.get(s.lower(), s)
def normalize_difficulty(v):
    if v is None: return "Beginner"
    return DIFFICULTY_MAP.get(str(v).strip().lower(), str(v).strip().title() if str(v).strip() else "Beginner")
def combine_course_fields(row):
    parts=[]
    for f in ["title","description","tags","subject"]:
        v=row.get(f,"") if isinstance(row, dict) else getattr(row,f,"")
        if v is None: continue
        try:
            if pd.isna(v): continue
        except Exception: pass
        parts.append(clean_text(v))
    return " ".join([p for p in parts if p]).strip()
def preprocess_courses(df):
    if df is None: return pd.DataFrame(columns=["title","platform","subject","description","tags","difficulty","url","price_type","combined_text"])
    df=df.copy()
    for c in ["title","platform","subject","description","tags","difficulty","url","price_type"]:
        if c not in df.columns: df[c]=""
    df=df.fillna("")
    # drop duplicates by url then title+platform
    if "url" in df.columns:
        df=df.drop_duplicates(subset=["url"], keep="first")
    df=df.drop_duplicates(subset=["title","platform"], keep="first")
    for c in ["title","description","tags","subject"]:
        df[c]=df[c].apply(lambda x: str(x).strip())
    df["platform"]=df["platform"].apply(normalize_platform)
    df["difficulty"]=df["difficulty"].apply(normalize_difficulty)
    df["combined_text"]=df.apply(combine_course_fields, axis=1)
    return df.reset_index(drop=True)
def build_user_profile(skills, learning_goal, experience_level, preferred_subject):
    parts=[]
    if skills:
        if isinstance(skills, (list,tuple)): parts.extend([clean_text(s) for s in skills])
        else: parts.append(clean_text(skills))
    if learning_goal: parts.append(clean_text(learning_goal))
    if experience_level: parts.append(clean_text(experience_level))
    if preferred_subject: parts.append(clean_text(preferred_subject))
    return " ".join([p for p in parts if p]).strip()
