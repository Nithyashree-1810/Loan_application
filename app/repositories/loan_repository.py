from sqlalchemy.orm import Session
from app.models.loan_model import LoanApplication

class LoanRepository:

    def create(self, db: Session, loan: LoanApplication):
        db.add(loan)
        db.commit()
        db.refresh(loan)
        return loan

    def get_by_id(self, db: Session, loan_id: int):
        return db.query(LoanApplication).filter(LoanApplication.id == loan_id).first()

    def get_all(self, db: Session):
        return db.query(LoanApplication).all()

    def update(self, db: Session, loan: LoanApplication):
        db.commit()
        db.refresh(loan)
        return loan
    