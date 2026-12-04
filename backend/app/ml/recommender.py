"""Course recommendation: cosine similarity over TF-IDF vectors.

Rules that define this engine (all covered by tests):
- A course must reach MIN_SIMILARITY to be recommended — the list is
  never padded with irrelevant courses.
- An EXPLICIT difficulty filter is a hard wall.
- The student's experience level is only a preference: courses of that
  level rank first, but a strong course of another level is never
  hidden (otherwise a newly added course is invisible to most users).
- Platform and subject filters, when passed, are hard filters.
"""
from sklearn.metrics.pairwise import cosine_similarity

from app.ml.model_manager import model_manager
from app.ml.preprocessing import build_user_profile

MIN_SIMILARITY = 0.01


def _same_level(course_level, wanted):
    return str(course_level or "").lower() == str(wanted or "").lower()


def recommend_courses(skills, learning_goal, experience_level, preferred_subject,
                      platform=None, difficulty=None, top_n=5, subject=None):
    """Return up to `top_n` course dicts ranked by match, best first."""
    vectorizer, matrix, df = model_manager.get()
    if vectorizer is None or matrix is None or df is None or len(df) == 0:
        return []

    profile = build_user_profile(skills, learning_goal, experience_level, preferred_subject)
    if not profile:
        return []

    user_vector = vectorizer.transform([profile])
    similarities = cosine_similarity(user_vector, matrix).flatten()

    soft_level = difficulty or experience_level
    explicit_level = difficulty

    results = []
    for idx, score in enumerate(similarities):
        if score < MIN_SIMILARITY:
            continue
        row = df.iloc[idx]

        if explicit_level and not _same_level(row.get("difficulty", ""), explicit_level):
            continue
        if platform and not _same_level(row.get("platform", ""), platform):
            continue
        if subject and not _same_level(row.get("subject", ""), subject):
            continue

        item = row.to_dict()
        item["similarity_score"] = float(score)
        item["similarity_percentage"] = round(float(score) * 100, 2)
        item["score"] = float(score)
        item["_level_match"] = 1 if soft_level and _same_level(row.get("difficulty", ""), soft_level) else 0

        # Normalize the id field (Mongo _id or dataset course_id).
        if "id" not in item and "_id" in item:
            item["id"] = str(item.pop("_id"))
        elif "_id" in item:
            item["id"] = str(item.pop("_id"))
        results.append(item)

    # Level-matching courses first; within each group, best score first.
    results.sort(key=lambda x: (x.get("_level_match", 0), x["similarity_score"]), reverse=True)
    for item in results:
        item.pop("_level_match", None)
    return results[:int(top_n)]
