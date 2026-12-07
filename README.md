# LearnSphere AI — AI-Powered Personalized Free Course Recommendation System

![LearnSphere AI Banner](frontend/public/learnsphere-banner.png)

## 1. Project Overview
Beginners waste hours searching scattered platforms for a suitable free course. This system takes a learner's **current skills, learning goals, experience level and preferred subject** and returns the **Top 5–10 most relevant free courses**, ranked by a real Machine Learning model — not hardcoded lists.

## 2. Problem Statement
Course information is scattered across Coursera, edX, Udemy, YouTube, freeCodeCamp, Google, Microsoft Learn, Kaggle and others, with almost no personalised guidance for beginners.

## 3. Objectives
- Personalised Top 5–10 free-course recommendations using genuine ML
- Secure Admin Panel to add / update / delete / bulk-upload (CSV) courses
- Recommendation model that **rebuilds automatically** whenever the dataset changes
- Live analytics from real database data

## 4. Technology Stack
| Layer | Technology |
|---|---|
| Frontend | React + Vite, JavaScript, Tailwind CSS, Axios, React Router, Lucide, Recharts |
| Backend | Python, FastAPI, Uvicorn, Pydantic v2 |
| Machine Learning | Pandas, NumPy, Scikit-learn — TF-IDF + Cosine Similarity |
| Database | **MongoDB (MongoDB Atlas)** via PyMongo |
| Authentication | JWT (python-jose), Argon2 password hashing |
| Deployment | Frontend: Vercel · Backend: Render · Database: MongoDB Atlas |
| Testing | Pytest, FastAPI TestClient (MongoMock for DB) |

## 5. Architecture
```
React Frontend (Vercel)
        |  HTTPS REST API
FastAPI Backend (Render)
        |----------------------|
   ML Engine               MongoDB Atlas
   TF-IDF Vectorizer       collections: courses, admin_users
   Cosine Similarity
        |
Personalized Recommendations
```
The backend owns all business logic, ML, authentication and database access. The frontend only presents data and calls the API. No secrets ever live in the frontend.

## 6. Project Folder Structure
See the repository tree: `frontend/` (React app), `backend/app/` (`routes/`, `ml/`, `database/`, `schemas/`, `authentication/`, `services/`, `utils/`), `backend/tests/`, `dataset/free_courses.csv`.

## 7–9. Machine Learning Workflow, TF-IDF & Cosine Similarity (simple words)
1. **Preprocessing** (`ml/preprocessing.py`): clean text (lowercase, remove extra spaces/symbols), handle missing values and duplicates, then build one `combined_text` per course from **title + description + tags + subject**.
2. **User profile** (`build_user_profile()`): the learner's skills + goal + experience + subject are cleaned the same way into one text.
3. **TF-IDF**: words that are important in a course but rare across all courses get high weight; common words ("course", "learn") get low weight. The vectorizer is fitted **once on all courses**; the user profile is only *transformed* with that same vectorizer — never fitted separately.
4. **Cosine Similarity**: measures the angle between the user vector and every course vector. Same direction = very similar = high score. Scores are returned by the API and shown as percentages.
5. **Filtering & ranking**: experience level filters difficulty by default (Beginner → Beginner courses, etc.); platform / subject / explicit difficulty filters also apply. Results below a minimum similarity (0.01) are dropped — the system never fills the list with irrelevant courses.
6. **Dynamic rebuild** (`rebuild_recommendation_model()`): after every admin add/update/delete/CSV import, the backend reloads courses from MongoDB, re-runs preprocessing, refits TF-IDF and rebuilds the matrix. The new model is built separately and swapped in only on success; if rebuilding fails, the previous valid model keeps serving. Model and dataset versions are tracked in a thread-safe model manager.

## 10. Database Schema (MongoDB)
**courses**: `_id`, `title`, `platform`, `subject`, `description`, `tags`, `difficulty` (Beginner/Intermediate/Advanced), `url` (unique index), `price_type` (Free), `created_at`, `updated_at`. Indexes on platform, subject, difficulty.
**admin_users**: `_id`, `username` (unique index), `password_hash` (Argon2), `is_active`, `created_at`.

## 11. API Documentation
Swagger UI: `GET /docs` on the backend.
- Auth: `POST /api/auth/login`, `GET /api/auth/me`, `POST /api/auth/logout`
- Recommendations: `POST /api/recommendations`, `GET /api/recommendations/filters`
- Public: `GET /api/courses`, `GET /api/courses/{course_id}`
- Admin (JWT): `POST|GET /api/admin/courses`, `PUT|DELETE /api/admin/courses/{course_id}`, `POST /api/admin/courses/upload` (CSV, merge/replace), `GET /api/admin/courses/export`
- Analytics (JWT): `GET /api/admin/analytics`
- System: `GET /health`

## 12–13. Frontend Installation
```bash
cd frontend
cp .env.example .env   # set VITE_API_BASE_URL=http://localhost:8000
npm install
npm run dev            # http://localhost:5173
```

## 14–15. Backend Installation, MongoDB Setup & Environment Variables
1. Create a free cluster at [MongoDB Atlas](https://www.mongodb.com/atlas), create a database user (read/write on database `course_recommendation`), allow your IP (or `0.0.0.0/0` for Render), and copy the connection string: `mongodb+srv://USER:PASSWORD@HOST/`
2. ```bash
   cd backend
   python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
   cp .env.example .env
   uvicorn app.main:app --reload --port 8000         # http://localhost:8000/docs
   ```
Backend `.env`:
```
MONGODB_URL=mongodb+srv://USER:PASSWORD@HOST/
MONGODB_DB_NAME=course_recommendation
JWT_SECRET_KEY=<generate a long random secret>
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
FRONTEND_URL=http://localhost:5173
ADMIN_USERNAME=admin
ADMIN_INITIAL_PASSWORD=<strong password>
```
On first start the backend creates indexes, creates the admin **only if none exists** (it never resets an existing admin), seeds the 2,050-course dataset if the collection is empty, and builds the ML model.

## 16. Local Development
Run the backend (port 8000) and frontend (port 5173) in two terminals as above. Open the frontend, click **Start Learning**, fill the form, and get ranked recommendations.

## 17. Admin Setup
Log in at `/login` with `ADMIN_USERNAME` / `ADMIN_INITIAL_PASSWORD`. From the Admin Panel you can view analytics, add/edit/delete courses, bulk-upload CSV (validate → preview stats/errors → merge or replace; an invalid CSV never destroys existing data), and export CSV. Every successful change rebuilds the ML model automatically.

## 18. Test Instructions
```bash
cd backend
pytest -q
```
Tests use an in-memory MongoMock database — no real MongoDB needed. Coverage: preprocessing, TF-IDF/cosine ranking, Top 5/Top 10, difficulty/platform/subject filters, empty results, dynamic model updates (add/update/delete/CSV), auth (valid/invalid/unauthorized), and course CRUD + analytics APIs. **Verified result: 26 passed.**

## 19. Render Deployment (Backend)
1. Push/import the project, or use the included `backend/render.yaml` Blueprint.
2. Root Directory: `backend` · Build: `pip install -r requirements.txt` · Start: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
3. Set all backend env vars from §15, with `FRONTEND_URL` = your Vercel URL. In Atlas, allow network access from anywhere (`0.0.0.0/0`) because Render has no fixed IP.
4. Verify: `https://<your-backend>.onrender.com/health` returns healthy. Note: Render free tier sleeps after inactivity; the first request can take ~50 seconds.

## 20. Vercel Deployment (Frontend)
1. Import the project, set Root Directory: `frontend`.
2. Set `VITE_API_BASE_URL` = your Render backend URL (no trailing slash).
3. Deploy. `vercel.json` already provides the SPA fallback so refreshes on nested routes work.
4. Copy the Vercel URL back into the backend's `FRONTEND_URL` on Render and redeploy the backend (CORS).

## 21. Troubleshooting
- **Backend won't start / DB error:** check `MONGODB_URL` format — user and password come *before* the `@`, with no slash before the username; confirm the Atlas user exists and has read/write on `course_recommendation`.
- **CORS errors:** `FRONTEND_URL` on Render must exactly match the Vercel URL.
- **401 on admin APIs:** log in again; tokens expire after `ACCESS_TOKEN_EXPIRE_MINUTES`.
- **Empty recommendations:** the profile may match nothing above the relevance threshold — broaden skills/goal or clear filters. This is by design; irrelevant courses are never padded in.
- **First load slow:** Render free-tier cold start (~50s). Retry once.

## 22. Future Improvements
User accounts with saved learning paths, hybrid collaborative filtering, course ratings/reviews, learning-path sequencing, and model caching to persistent storage.

---
*Academic project. Dataset: 2,050 genuinely free courses with real URLs across 532 subjects — the project's curated catalog (freeCodeCamp, Kaggle Learn, Microsoft Learn, Google, MIT OCW, Khan Academy, Cisco NetAcad and more) merged with public edX, Coursera and free-Udemy course datasets; paid courses were excluded and duplicates removed by URL. Where a platform also sells certificates, the course content itself is free to access or audit.*

## 23. All-Subject AI Layers (Auto-Detect, Gemini, YouTube)

LearnSphere answers in three layers, so ANY subject gets help — not only
the subjects stored in the catalog:

1. **Catalog ML (TF-IDF + Cosine Similarity)** — real courses with match
   percentages. The student's subject is **auto-detected** from their own
   words (`app/ml/subject_detection.py`, 29 subjects) — no dropdown needed.
2. **Gemini LLM layer** (`GEMINI_API_KEY`) — for subjects the catalog
   cannot truly match: an **AI Study Guide** (overview, roadmap, key
   topics, suggested courses) at `GET /api/external/ai-guide`, and a
   ChatGPT-style **AI Assistant** chat at `POST /api/external/chat`
   (page: `/assistant`). The LLM never outputs links — course titles are
   turned into official-platform search buttons, so no hallucinated URL
   can ever reach the screen.
3. **YouTube Data API layer** (`YOUTUBE_API_KEY`) — real, course-only
   video lessons (long videos only, Shorts filtered) at
   `GET /api/external/youtube`, cached for 6 hours to protect quota.

Both API keys are optional: with no key, that layer disables itself
silently and the remaining layers keep working. Experience level is a
ranking preference, not a hard filter, so a newly added course is
findable by every student; an explicit difficulty filter stays strict.
