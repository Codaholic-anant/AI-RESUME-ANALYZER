import io
import base64
import re
from fastapi import FastAPI, File, UploadFile, Form, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
import matplotlib.pyplot as plt

from backend.app.resume_parser import extract_text_from_pdf
from backend.app.skill_matcher import match_Rs_JD
from database.db import get_db
from database.crud import save_match

app = FastAPI()

origins = ["http://localhost:3000", "http://127.0.0.1:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"Message": "API is running"}

# ---- Utility: Generate Charts ----
def generate_charts(matched_skills, missing_skills):
    charts = {}

    # Pie Chart
    labels = ["Matched Skills", "Missing Skills"]
    sizes = [len(matched_skills), len(missing_skills)]
    colors = ["#4CAF50", "#FF5733"]
    explode = (0.1, 0)
    plt.figure(figsize=(5,5))
    plt.pie(sizes, labels=labels, autopct="%1.1f%%", startangle=140, colors=colors, explode=explode)
    plt.title("Skill Match Pie Chart")
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    plt.close()
    buf.seek(0)
    charts["pie_chart"] = base64.b64encode(buf.getvalue()).decode("utf-8")

    # Bar Chart
    plt.figure(figsize=(6,4))
    plt.bar(["Matched", "Missing"], sizes, color=colors)
    plt.ylabel("Number of Skills")
    plt.title("Skill Match Bar Chart")
    buf = io.BytesIO()
    plt.savefig(buf, format="png")
    plt.close()
    buf.seek(0)
    charts["bar_chart"] = base64.b64encode(buf.getvalue()).decode("utf-8")

    return charts

# ---- Matching Endpoint ----
@app.post("/matching_skills/")
async def match_Resume_JD(
    resume: UploadFile = File(...),
    job_description: str = Form(...),
    db: Session = Depends(get_db)
):
    # Extract resume text
    file_bytes = await resume.read()
    RS_text = extract_text_from_pdf(file_bytes)

    # Clean text
    RS_text = re.sub(r'[^\x00-\x7F]+', ' ', RS_text)
    RS_text = RS_text.replace("\n", " ").replace("\t", " ").lower()

    # Match skills
    # Match skills
    match_data = match_Rs_JD(RS_text, job_description)

    matched_skills = match_data["matched_skills"]
    missing_skills = match_data["missing_skills"]
    match_percentage = match_data["match_percentage"]
    jd_skills = match_data["jd_skills"]

    # Save to DB
    save_match(db, RS_text, job_description, float(match_percentage))

    # Generate charts
    charts = generate_charts(matched_skills, missing_skills)

    return {
        "jd_skills": jd_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": f"{match_percentage}%",
        "pie_chart_base64": charts["pie_chart"],
        "bar_chart_base64": charts["bar_chart"]
    }

