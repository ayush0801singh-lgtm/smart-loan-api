def evaluate_loan_risk(amount: float, term_months: int, annual_income: float, credit_score: int) -> dict:
    """
    Evaluates loan risk based on financial attributes with hard knockout guardrails.
    Returns a dictionary containing risk_score and recommended status.
    """
    # 1. Calculate underlying metrics safely
    monthly_income = annual_income / 12
    monthly_payment_estimate = amount / term_months if term_months > 0 else amount
    dti = monthly_payment_estimate / monthly_income if monthly_income > 0 else 1.0
    
    # 2. HARD KNOCKOUT GUARDRAIL (Early Return / Fail-Fast Pattern)
    # If the loan is over 5x annual income or monthly payments exceed total income, reject instantly.
    if dti >= 1.0 or amount > (annual_income * 5):
        return {
            "risk_score": 100.0,
            "recommended_status": "rejected"
        }

    # 3. Standard Risk Accumulation Logic (for normal, borderline cases)
    risk_score = 0.0
    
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

    # Clamp boundaries between 0 and 100
    risk_score = max(0.0, min(100.0, risk_score))
    status = "approved" if risk_score < 50 else "rejected"

    return {
        "risk_score": risk_score,
        "recommended_status": status
    }