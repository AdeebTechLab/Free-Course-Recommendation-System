"""Text preprocessing for the recommendation engine.

Every course and every student profile passes through the same cleaning
pipeline, so both sides are compared in the same "language": lowercase,
letters/numbers only, single spaces. Platform and difficulty labels are
normalized to one canonical spelling ("edx" -> "edX", "beginners" ->
"Beginner") so filters and the ML model never split one concept into two.
"""
import re

import pandas as pd

PLATFORM_MAP = {
    "freecodecamp": "freeCodeCamp",
    "free code camp": "freeCodeCamp",
    "edx": "edX",
    "coursera": "Coursera",
    "udemy": "Udemy",
    "youtube": "YouTube",
    "kaggle": "Kaggle",
    "google": "Google",
    "microsoft learn": "Microsoft Learn",
    "microsoft": "Microsoft Learn",
    "mit ocw": "MIT OpenCourseWare",
    "khan academy": "Khan Academy",
    "cisco": "Cisco Networking Academy",
}

DIFFICULTY_MAP = {
    "beginner": "Beginner",
    "beginners": "Beginner",
    "intermediate": "Intermediate",
    "advanced": "Advanced",
}

COURSE_TEXT_FIELDS = ["title", "description", "tags", "subject"]
COURSE_COLUMNS = [
    "title", "platform", "subject", "description",
    "tags", "difficulty", "url", "price_type",
]


def clean_text(text):
    """Lowercase, keep only letters/numbers, collapse whitespace."""
    if text is None:
        return ""
    try:
        if pd.isna(text):
            return ""
    except Exception:
        pass
    text = str(text).lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text


def normalize_platform(value):
    """Map any platform spelling to its canonical display name."""
    if value is None:
        return ""
    text = str(value).strip()
    return PLATFORM_MAP.get(text.lower(), text)


def normalize_difficulty(value):
    """Map any difficulty spelling to Beginner/Intermediate/Advanced."""
    if value is None:
        return "Beginner"
    text = str(value).strip()
    if not text:
        return "Beginner"
    return DIFFICULTY_MAP.get(text.lower(), text.title())


def combine_course_fields(row):
    """Join a course's title, description, tags and subject into one text.

    This combined text is what TF-IDF studies for the course.
    """
    parts = []
    for field in COURSE_TEXT_FIELDS:
        value = row.get(field, "") if isinstance(row, dict) else getattr(row, field, "")
        if value is None:
            continue
        try:
            if pd.isna(value):
                continue
        except Exception:
            pass
        parts.append(clean_text(value))
    return " ".join(part for part in parts if part).strip()


def preprocess_courses(df):
    """Clean a raw courses DataFrame and add the ML `combined_text` column.

    - guarantees every expected column exists
    - drops duplicate courses (same URL, then same title+platform)
    - normalizes platform and difficulty labels
    """
    if df is None:
        return pd.DataFrame(columns=COURSE_COLUMNS + ["combined_text"])

    df = df.copy()
    for column in COURSE_COLUMNS:
        if column not in df.columns:
            df[column] = ""
    df = df.fillna("")

    if "url" in df.columns:
        df = df.drop_duplicates(subset=["url"], keep="first")
    df = df.drop_duplicates(subset=["title", "platform"], keep="first")

    for column in ["title", "description", "tags", "subject"]:
        df[column] = df[column].apply(lambda value: str(value).strip())
    df["platform"] = df["platform"].apply(normalize_platform)
    df["difficulty"] = df["difficulty"].apply(normalize_difficulty)
    df["combined_text"] = df.apply(combine_course_fields, axis=1)
    return df.reset_index(drop=True)


def build_user_profile(skills, learning_goal, experience_level, preferred_subject):
    """Build the student's profile text with the same cleaning as courses."""
    parts = []
    if skills:
        if isinstance(skills, (list, tuple)):
            parts.extend(clean_text(skill) for skill in skills)
        else:
            parts.append(clean_text(skills))
    if learning_goal:
        parts.append(clean_text(learning_goal))
    # NOTE: experience_level and preferred_subject are deliberately NOT
    # added to the profile text. They are matching CONTROLS, not content:
    # the level is applied by the recommender's soft/hard level logic and
    # the subject by detection + the subject filter. Putting the words
    # "Advanced"/"Beginner"/"Other" into the TF-IDF query made them match
    # course text literally (every course titled "Advanced ..."), which
    # flooded results with junk once the catalog grew to 2,050 courses.
    return " ".join(part for part in parts if part).strip()
