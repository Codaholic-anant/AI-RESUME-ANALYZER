from sqlalchemy.orm import Session
from .models import ResumeMatch

def save_match(db:Session , resume_text: str , jd_text:str , match : float):
    new_record = ResumeMatch(
        resume_text = resume_text,
        jd_text = jd_text,
        match_percentage= match
    )

    db.add(new_record)
    db.commit()
    db.refresh(new_record)
    return new_record