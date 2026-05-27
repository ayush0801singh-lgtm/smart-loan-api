from sqlalchemy import Column, Integer, Float, String, Enum, ForeignKey
from sqlalchemy.orm import relationship
from db.database import Base
import enum

class LoanStatus(str, enum.Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"

class LoanApplication(Base):
    __tablename__ = "loan_applications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    amount = Column(Float, nullable=False)
    term_months = Column(Integer, nullable=False)
    annual_income = Column(Float, nullable=False)
    credit_score = Column(Integer, nullable=False)
    status = Column(Enum(LoanStatus), default=LoanStatus.pending)
    risk_score = Column(Float, nullable=True)

    user = relationship("User")
