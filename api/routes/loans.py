from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from db.database import get_db
from models.loan import LoanApplication, LoanStatus
from models.user import User
from schemas.loan import LoanCreate, LoanResponse, LoanUpdate
from api.deps import get_current_user, get_current_admin
from services.risk_engine import evaluate_loan_risk

router = APIRouter()

@router.post("/", response_model=LoanResponse)
async def apply_for_loan(
    loan_in: LoanCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    evaluation = evaluate_loan_risk(
        amount=loan_in.amount,
        term_months=loan_in.term_months,
        annual_income=loan_in.annual_income,
        credit_score=loan_in.credit_score
    )
    
    loan = LoanApplication(
        **loan_in.model_dump(),
        user_id=current_user.id,
        status=evaluation["recommended_status"],
        risk_score=evaluation["risk_score"]
    )
    db.add(loan)
    await db.commit()
    await db.refresh(loan)
    return loan

@router.get("/", response_model=List[LoanResponse])
async def get_loans(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    if current_user.role == "admin":
        result = await db.execute(select(LoanApplication))
    else:
        result = await db.execute(
            select(LoanApplication).filter(LoanApplication.user_id == current_user.id)
        )
    return result.scalars().all()

@router.get("/{loan_id}", response_model=LoanResponse)
async def get_loan(
    loan_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    result = await db.execute(select(LoanApplication).filter(LoanApplication.id == loan_id))
    loan = result.scalar_one_or_none()
    if not loan:
        raise HTTPException(status_code=404, detail="Loan application not found")
    if loan.user_id != current_user.id and current_user.role != "admin":
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return loan

@router.patch("/{loan_id}/status", response_model=LoanResponse)
async def update_loan_status(
    loan_id: int,
    loan_update: LoanUpdate,
    db: AsyncSession = Depends(get_db),
    current_admin: User = Depends(get_current_admin),
):
    result = await db.execute(select(LoanApplication).filter(LoanApplication.id == loan_id))
    loan = result.scalar_one_or_none()
    if not loan:
        raise HTTPException(status_code=404, detail="Loan application not found")
    
    loan.status = loan_update.status
    await db.commit()
    await db.refresh(loan)
    return loan
