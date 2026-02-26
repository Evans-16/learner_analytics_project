from app.database import engine, Base
from app.models import student, assessment, result, progress

Base.metadata.create_all(bind=engine)

print("Database tables created successfully!")