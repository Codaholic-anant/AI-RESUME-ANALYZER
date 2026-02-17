import re
from rapidfuzz import fuzz
from backend.app.skill_extractor import jobSkill

# ---- Utility: Clean Text ----
def clean_text(text):
    text = re.sub(r'[^\x00-\x7F]+', ' ', text)  # remove non-ascii
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)  # collapse whitespace
    return text

# ---- Main function to match skills ----
def match_Rs_JD(RS_text, Jd_text, threshold=80):
    resume_text = clean_text(RS_text)
    job_description = clean_text(Jd_text)

    jd_skills = jobSkill(job_description)
    matched_skills = []
    missing_skills = []

    for skill in jd_skills:
        score = fuzz.partial_ratio(skill, resume_text)
        if score >= threshold:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    match_percentage = round(len(matched_skills)/len(jd_skills)*100, 2) if jd_skills else 0

    return {
        "jd_skills": jd_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": match_percentage
    }
