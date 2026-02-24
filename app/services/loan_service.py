from fastapi import HTTPException
from app.models.loan_model import LoanApplication

class LoanService:

    def __init__(self, repository):
        self.repository = repository

    def create_loan(self, db, loan_data):
        eligibility_limit = loan_data.income * 10

        if loan_data.loan_amount > eligibility_limit:
            raise HTTPException(
                status_code=400,
                detail="Loan amount exceeds eligibility limit"
            )

        loan = LoanApplication(
            applicant_name=loan_data.applicant_name,
            income=loan_data.income,
            loan_amount=loan_data.loan_amount,
            status="PENDING"
        )

        return self.repository.create(db, loan)

    def get_loan(self, db, loan_id: int):
        loan = self.repository.get_by_id(db, loan_id)
        if not loan:
            raise HTTPException(status_code=404, detail="Loan application not found")
        return loan

    def get_all_loans(self, db):
        return self.repository.get_all(db)

    def approve_loan(self, db, loan_id: int):
        loan = self.get_loan(db, loan_id)

        if loan.status != "PENDING":
            raise HTTPException(
                status_code=400,
                detail="Only pending loans can be approved"
            )

        loan.status = "APPROVED"
        return self.repository.update(db, loan)

    def reject_loan(self, db, loan_id: int):
        loan = self.get_loan(db, loan_id)

        if loan.status != "PENDING":
            raise HTTPException(
                status_code=400,
                detail="Only pending loans can be rejected"
            )

        loan.status = "REJECTED"
        return self.repository.update(db, loan)