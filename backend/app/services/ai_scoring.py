# backend/app/services/ai_scoring.py
import re

# Example weighted keywords with optional synonyms
KEYWORD_WEIGHTS = {
    "UX Designer": 5,
    "user research": 4,
    "interaction design": 4,
    "prototyping": 4,
    "Figma": 3,
    "Adobe XD": 3,
    "portfolio": 2,
    "projects": 2,
    "wireframes": 2,
    "user testing": 3,
    "problem-solving": 2,
}

STOPWORDS = {"and", "the", "with", "a", "an", "of", "to", "for", "in", "on", "at"}

def clean_text(text):
    """Lowercase, remove special chars, and split words"""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    words = text.split()
    words = [w for w in words if w not in STOPWORDS]
    return words

def score_resume_local(resume_text, job_description):
    """Score resume based on weighted keyword matches"""
    resume_words = clean_text(resume_text)
    jd_words = clean_text(job_description)

    score = 0
    max_score = sum(KEYWORD_WEIGHTS.values())

    for keyword, weight in KEYWORD_WEIGHTS.items():
        # check if keyword (or all words in keyword) exist in resume
        keyword_words = clean_text(keyword)
        if all(k in resume_words for k in keyword_words):
            score += weight

    # normalize to 0-100
    final_score = int((score / max_score) * 100)
    return final_score