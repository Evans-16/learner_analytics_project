from .student import Student
from .assessment import Assessment
from .result import Result
from .progress import Progress

# This makes it easier for SQLAlchemy to 'see' all models at once
__all__ = ["Student", "Assessment", "Result", "Progress"]