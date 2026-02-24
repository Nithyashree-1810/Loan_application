from app.core.config import SessionLocal
from app.repositories.loan_repository import LoanRepository
from app.services.loan_service import LoanService

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_loan_service():
    return LoanService(LoanRepository())