from pydantic import BaseModel
from typing import Optional
from models.loan import LoanStatus

class LoanBase(BaseModel):
    amount: float
    term_months: int
    annual_income: float
    credit_score: int

class LoanCreate(LoanBase):
    pass

class LoanResponse(LoanBase):
    id: int
    user_id: int
    status: LoanStatus
    risk_score: Optional[float]

    class Config:
        from_attributes = True

class LoanUpdate(BaseModel):
    status: LoanStatus
