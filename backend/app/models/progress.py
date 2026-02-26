from sqlalchemy import Column, Integer, String, Float, ForeignKey
from app.database import Base

class Progress(Base):
    __tablename__ = "progress"

    id = Column(Integer, primary_key=True)
    student_id = Column(Integer, ForeignKey("students.id"))
    subject = Column(String)
    time_spent = Column(Float)
    mastery = Column(Float)
