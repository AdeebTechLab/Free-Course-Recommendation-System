import threading, pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from app.ml.preprocessing import preprocess_courses
class ModelManager:
    def __init__(self):
        self._lock=threading.RLock()
        self.vectorizer=None; self.feature_matrix=None; self.courses_df=pd.DataFrame(); self.version=0; self.dataset_version=0; self.last_error=None
    def rebuild(self, courses):
        return rebuild_recommendation_model(courses, manager=self)
    def get(self):
        with self._lock: return self.vectorizer, self.feature_matrix, self.courses_df
model_manager=ModelManager()
def rebuild_recommendation_model(courses=None, manager=None):
    mgr=manager or model_manager
    # if courses None, load from DB
    if courses is None:
        from app.database.database_operations import get_all_courses
        courses=get_all_courses()
    try:
        df=pd.DataFrame(courses) if courses else pd.DataFrame(columns=["title","platform","subject","description","tags","difficulty","url","price_type"])
        processed=preprocess_courses(df)
        if processed.empty:
            with mgr._lock:
                mgr.vectorizer=None; mgr.feature_matrix=None; mgr.courses_df=processed; mgr.version+=1; mgr.dataset_version+=1; mgr.last_error=None
            return True
        vectorizer=TfidfVectorizer(stop_words="english", ngram_range=(1,2))
        matrix=vectorizer.fit_transform(processed["combined_text"])
        with mgr._lock:
            mgr.vectorizer=vectorizer; mgr.feature_matrix=matrix; mgr.courses_df=processed; mgr.version+=1; mgr.dataset_version+=1; mgr.last_error=None
        return True
    except Exception as e:
        with mgr._lock: mgr.last_error=str(e)
        return False
