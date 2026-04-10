from sentence_transformers import SentenceTransformer, util
import torch

# Load the embedding model once
model = SentenceTransformer('all-MiniLM-L6-v2')

# Example: skills an engineering company wants
target_skills = [
    # Programming
    "Python", "Java", "C++", "JavaScript", "TypeScript",

    # Web Development
    "React", "Angular", "Vue", "Node.js", "Express.js",
    "HTML", "CSS", "REST APIs",

    # AI / Data
    "Machine Learning", "Deep Learning", "Data Analysis",
    "Natural Language Processing", "Computer Vision",
    "Pandas", "NumPy", "TensorFlow", "PyTorch",

    # Cloud / DevOps
    "AWS", "Azure", "Google Cloud", "Docker", "Kubernetes",
    "CI/CD", "Git", "Linux",

    # Databases
    "SQL", "MySQL", "PostgreSQL", "MongoDB",

    # Software Engineering
    "Data Structures", "Algorithms", "System Design",
    "OOP", "Microservices",

    # Soft Skills
    "Communication", "Teamwork", "Leadership",
    "Problem Solving", "Critical Thinking"
]
def ai_score_resume(resume_text: str):
    if not resume_text.strip():
        return {"score": 0, "matched_skills": [], "message": "No content detected"}

    resume_embedding = model.encode(resume_text, convert_to_tensor=True)
    skills_embeddings = model.encode(target_skills, convert_to_tensor=True)

    cos_scores = util.cos_sim(resume_embedding, skills_embeddings)[0]

    matched_skills = []
    
    for i, score in enumerate(cos_scores):
        print(target_skills[i], float(score))  # DEBUG
        if score > 0.3:   # 🔥 LOWERED
            matched_skills.append(target_skills[i])

    score_percent = int((len(matched_skills) / 10) * 100)
    score_percent = min(score_percent, 100)

    return {
        "score": score_percent,
        "matched_skills": matched_skills,
        "message": "Resume analyzed successfully (AI scoring)"
    }