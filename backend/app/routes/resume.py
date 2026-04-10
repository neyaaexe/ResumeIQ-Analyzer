from sentence_transformers import SentenceTransformer, util

# Load model once
model = SentenceTransformer('all-MiniLM-L6-v2')

# Skills to check
target_skills = [
    "Python", "Machine Learning", "Data Analysis", "Docker",
    "Kubernetes", "React", "Cloud Computing", "Communication",
    "Problem Solving", "Teamwork"
]

def ai_score_resume(resume_text: str):
    if not resume_text.strip():
        return {
            "score": 0,
            "matched_skills": [],
            "message": "No content detected"
        }

    # Convert text to embeddings
    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    skills_embeddings = model.encode(target_skills, convert_to_tensor=True)

    # Compare similarity
    cos_scores = util.cos_sim(resume_embedding, skills_embeddings)[0]

    matched_skills = []
    for i, score in enumerate(cos_scores):
        if score > 0.5:
            matched_skills.append(target_skills[i])

    score = int((len(matched_skills) / len(target_skills)) * 100)

    return {
        "score": score,
        "matched_skills": matched_skills,
        "message": "Resume analyzed successfully (AI scoring)"
    }