
def get_best_strategy(loan_amount, interest_rate, monthly_income, term_years):
    monthly_interest = (interest_rate / 100) / 12
    months = term_years * 12

    if monthly_interest == 0:
        monthly_payment = loan_amount / months
    else:
        monthly_payment = (loan_amount * monthly_interest) / (1 - (1 + monthly_interest) ** -months)

    total_payment = monthly_payment * months
    total_interest = total_payment - loan_amount

    return {
        "monthly_payment": round(monthly_payment, 2),
        "total_payment": round(total_payment, 2),
        "total_interest": round(total_interest, 2),
        "strategy": "Avalanche Method (Pay highest interest first)"
    }
