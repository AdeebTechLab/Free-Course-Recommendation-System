"""Thread-safe holder for the trained recommendation model.

The model (TF-IDF vectorizer + course matrix) lives in memory. Rebuilds
follow a safe-swap pattern: a brand-new model is trained completely on
the side and swapped in under a lock only when training succeeded — a
failed rebuild keeps the previous model serving, so the site never
breaks mid-change.
"""
import threading

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

from app.ml.preprocessing import preprocess_courses

EMPTY_COLUMNS = [
    "title", "platform", "subject", "description",
    "tags", "difficulty", "url", "price_type",
]


class ModelManager:
    """Owns the current vectorizer, feature matrix and course DataFrame."""

    def __init__(self):
        self._lock = threading.RLock()
        self.vectorizer = None
        self.feature_matrix = None
        self.courses_df = pd.DataFrame()
        self.version = 0
        self.dataset_version = 0
        self.last_error = None

    def rebuild(self, courses):
        return rebuild_recommendation_model(courses, manager=self)

    def get(self):
        """Return (vectorizer, feature_matrix, courses_df) atomically."""
        with self._lock:
            return self.vectorizer, self.feature_matrix, self.courses_df


model_manager = ModelManager()


def rebuild_recommendation_model(courses=None, manager=None):
    """Train a fresh TF-IDF model from `courses` (or the DB) and swap it in.

    Returns True on success. On any failure the previous model stays
    active, the error is recorded on the manager, and False is returned.
    """
    mgr = manager or model_manager
    if courses is None:
        from app.database.database_operations import get_all_courses
        courses = get_all_courses()

    try:
        raw = pd.DataFrame(courses) if courses else pd.DataFrame(columns=EMPTY_COLUMNS)
        processed = preprocess_courses(raw)

        if processed.empty:
            with mgr._lock:
                mgr.vectorizer = None
                mgr.feature_matrix = None
                mgr.courses_df = processed
                mgr.version += 1
                mgr.dataset_version += 1
                mgr.last_error = None
            return True

        vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        matrix = vectorizer.fit_transform(processed["combined_text"])

        with mgr._lock:
            mgr.vectorizer = vectorizer
            mgr.feature_matrix = matrix
            mgr.courses_df = processed
            mgr.version += 1
            mgr.dataset_version += 1
            mgr.last_error = None
        return True
    except Exception as exc:  # keep the old model serving, record the cause
        with mgr._lock:
            mgr.last_error = str(exc)
        return False
