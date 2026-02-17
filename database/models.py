from sqlalchemy import Column, Integer , String, Float

from .db import Base

class ResumeMatch(Base):
    __tablename__ = "resume_matches"

    id = Column(Integer , primary_key=True, index = True)
    resume_text = Column(String)
    jd_text = Column(String)
    match_percentage = Column(Float)





