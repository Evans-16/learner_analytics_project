from sqlalchemy import Column, Integer, String
from app.database import Base

class Assessment(Base):
    __tablename__ = "assessments"

    id = Column(Integer, primary_key=True)
    subject = Column(String, nullable=False)
    total_marks = Column(Integer)
    difficulty = Column(String)
