from sklearn.metrics.pairwise import cosine_similarity
from app.ml.preprocessing import build_user_profile, clean_text
from app.ml.model_manager import model_manager
MIN_SIMILARITY=0.01
def recommend_courses(skills, learning_goal, experience_level, preferred_subject, platform=None, difficulty=None, top_n=5, subject=None):
    vectorizer, matrix, df = model_manager.get()
    if vectorizer is None or matrix is None or df is None or len(df)==0:
        return []
    profile=build_user_profile(skills, learning_goal, experience_level, preferred_subject)
    if not profile: return []
    user_vec=vectorizer.transform([profile])
    sims=cosine_similarity(user_vec, matrix).flatten()
    soft_level=difficulty or experience_level
    explicit_level=difficulty
    results=[]
    for idx, score in enumerate(sims):
        if score < MIN_SIMILARITY: continue
        row=df.iloc[idx]
        # An EXPLICIT difficulty filter is a hard wall (contract).
        # The experience level is only a preference: matching levels rank
        # first, but a strong course of another level is never hidden —
        # otherwise a newly added course is invisible to most students.
        if explicit_level and str(row.get("difficulty","")).lower()!=str(explicit_level).lower(): continue
        if platform and str(row.get("platform","")).lower()!=str(platform).lower(): continue
        if subject and str(row.get("subject","")).lower()!=str(subject).lower(): continue
        # preferred subject is soft boost via profile, not hard filter unless explicitly passed as subject param - keep spec: filtering section says apply subject filtering; we treat preferred as not hard to avoid empty for cross subjects, but if caller passes subject use it.
        item=row.to_dict()
        item["similarity_score"]=float(score); item["similarity_percentage"]=round(float(score)*100,2); item["score"]=float(score)
        item["_level_match"]=1 if soft_level and str(row.get("difficulty","")).lower()==str(soft_level).lower() else 0
        # ensure id
        if "id" not in item and "_id" in item: item["id"]=str(item.pop("_id"))
        elif "_id" in item: item["id"]=str(item.pop("_id"))
        results.append(item)
    results.sort(key=lambda x: (x.get("_level_match",0), x["similarity_score"]), reverse=True)
    for r in results: r.pop("_level_match", None)
    return results[:int(top_n)]
