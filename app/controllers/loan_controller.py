from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.schemas.loan_schema import LoanCreate, LoanResponse
from app.dependencies.loan_dependency import get_db, get_loan_service

router = APIRouter(prefix="/loans", tags=["Loans"])


@router.post("", response_model=LoanResponse, status_code=201)
def create_loan(
    loan: LoanCreate,
    db: Session = Depends(get_db),
    service = Depends(get_loan_service)
):
    return service.create_loan(db, loan)


@router.get("/{loan_id}", response_model=LoanResponse)
def get_loan(
    loan_id: int,
    db: Session = Depends(get_db),
    service = Depends(get_loan_service)
):
    return service.get_loan(db, loan_id)


@router.get("", response_model=list[LoanResponse])
def get_all_loans(
    db: Session = Depends(get_db),
    service = Depends(get_loan_service)
):
    return service.get_all_loans(db)


@router.put("/{loan_id}/approve")
def approve_loan(
    loan_id: int,
    db: Session = Depends(get_db),
    service = Depends(get_loan_service)
):
    loan = service.approve_loan(db, loan_id)
    return {
        "message": "Loan approved successfully",
        "status": loan.status
    }


@router.put("/{loan_id}/reject")
def reject_loan(
    loan_id: int,
    db: Session = Depends(get_db),
    service = Depends(get_loan_service)
):
    loan = service.reject_loan(db, loan_id)
    return {
        "message": "Loan rejected",
        "status": loan.status
    }