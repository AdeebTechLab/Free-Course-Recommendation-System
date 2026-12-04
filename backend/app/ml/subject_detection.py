"""Automatic subject detection from the student's own words.

The student types skills + a learning goal (like a Google search); this
module detects which subject they mean, so nobody has to pick a subject
from a dropdown. Detection is keyword/phrase based and fully explainable:
phrases score 3, single words score 1, the highest-scoring subject wins.
"""
from app.ml.preprocessing import clean_text

CATALOG_SUBJECTS = {
    "Programming", "Python", "Data Science", "Artificial Intelligence",
    "Machine Learning", "Web Development", "Cyber Security",
    "Cloud Computing", "Database Management", "Mobile App Development",
}

SUBJECT_SIGNALS = {
    "Operating Systems": ["operating system", "operating systems", "kernel", "deadlock", "process scheduling", "memory management", "os"],
    "Compiler Construction": ["compiler construction", "compiler", "compilers", "lexical analysis", "syntax analysis", "parsing", "parser"],
    "Computer Networks": ["computer networks", "computer network", "networking", "network", "tcp", "osi model", "routing"],
    "Software Engineering": ["software engineering", "sdlc", "agile", "scrum", "software testing", "uml", "software development life cycle"],
    "Database Management": ["database management", "database", "databases", "dbms", "sql", "mysql", "mongodb", "postgresql"],
    "Machine Learning": ["machine learning", "deep learning", "neural network", "neural networks", "model training", "ml"],
    "Artificial Intelligence": ["artificial intelligence", "ai", "chatbot", "chatbots", "llm", "nlp", "computer vision", "generative ai"],
    "Data Science": ["data science", "data analysis", "data analytics", "pandas", "data visualization", "statistics for data"],
    "Python": ["python", "django", "flask", "pandas library"],
    "Programming": ["programming", "coding", "java", "c++", "c programming", "javascript basics", "learn to code"],
    "Web Development": ["web development", "web developer", "html", "css", "javascript", "react", "frontend", "backend development", "full stack"],
    "Cyber Security": ["cyber security", "cybersecurity", "ethical hacking", "hacking", "penetration testing", "security"],
    "Cloud Computing": ["cloud computing", "cloud", "aws", "azure", "google cloud", "devops", "kubernetes", "docker"],
    "Mobile App Development": ["mobile app", "android", "ios", "flutter", "react native", "kotlin", "swift"],
    "Biology": ["biology", "biological", "cells", "cell biology", "genetics", "anatomy", "botany", "zoology", "microbiology"],
    "Chemistry": ["chemistry", "chemical", "organic chemistry", "inorganic chemistry", "molecules", "periodic table"],
    "Physics": ["physics", "mechanics", "thermodynamics", "optics", "quantum physics", "relativity"],
    "Mathematics": ["mathematics", "maths", "math", "algebra", "calculus", "geometry", "trigonometry", "probability"],
    "Statistics": ["statistics", "statistical", "probability and statistics", "hypothesis testing"],
    "English": ["english", "grammar", "vocabulary", "ielts", "english speaking"],
    "Business": ["business", "management", "marketing", "entrepreneurship", "business administration", "digital marketing"],
    "Accounting": ["accounting", "accountancy", "bookkeeping", "finance", "financial accounting", "auditing"],
    "Economics": ["economics", "economic", "microeconomics", "macroeconomics"],
    "Psychology": ["psychology", "psychological", "human behavior", "cognitive"],
    "Medicine": ["medicine", "medical", "nursing", "pharmacy", "pharmacology", "physiology"],
    "Graphic Design": ["graphic design", "ui ux", "ui design", "ux design", "photoshop", "illustrator", "figma"],
    "Electronics": ["electronics", "electronic", "circuits", "digital logic", "embedded systems", "arduino"],
    "History": ["history", "historical", "world history", "ancient history"],
    "Law": ["law", "legal studies", "constitutional law", "criminal law"],
}


def detect_subject(text):
    """Return the best-matching subject name for free text, or '' if none."""
    cleaned = f" {clean_text(text or '')} "
    if not cleaned.strip():
        return ""
    best, best_score = "", 0
    for subject, signals in SUBJECT_SIGNALS.items():
        score = 0
        for sig in signals:
            needle = f" {sig} " if " " not in sig else sig
            if needle in cleaned:
                score += 3 if " " in sig else 1
        if score > best_score:
            best, best_score = subject, score
    return best if best_score > 0 else ""
