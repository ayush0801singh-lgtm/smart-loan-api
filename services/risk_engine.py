def evaluate_loan_risk(amount: float, term_months: int, annual_income: float, credit_score: int) -> dict:
    """
    Evaluates loan risk based on financial attributes.
    Returns a dictionary containing risk_score and recommended status.
    """
    risk_score = 0.0
    
    monthly_income = annual_income / 12
    monthly_payment_estimate = amount / term_months
    dti = monthly_payment_estimate / monthly_income if monthly_income > 0 else 1.0
    
    if dti > 0.4:
        risk_score += 40
    elif dti > 0.2:
        risk_score += 20
        
    if credit_score < 600:
        risk_score += 50
    elif credit_score < 700:
        risk_score += 20
    else:
        risk_score -= 10
        
    risk_score = max(0.0, min(100.0, risk_score))
    
    status = "approved" if risk_score < 50 else "rejected"
    
    return {
        "risk_score": risk_score,
        "recommended_status": status
    }
