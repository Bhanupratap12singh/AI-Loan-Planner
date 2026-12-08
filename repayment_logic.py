"""Loan repayment calculation, affordability analysis, and strategy logic."""

import math


def _calculate_monthly_payment(principal: float, monthly_rate: float, months: int) -> float:
    """Return the fixed monthly EMI for a loan."""
    if monthly_rate == 0:
        return principal / months
    return (principal * monthly_rate) / (1 - (1 + monthly_rate) ** -months)


def _simulate_payoff(
    principal: float,
    monthly_rate: float,
    monthly_payment: float,
    max_months: int,
) -> tuple[int, float, list[dict]]:
    """Simulate month-by-month amortization and aggregate a yearly schedule."""
    balance = principal
    total_interest = 0.0
    months_taken = 0
    yearly_schedule = []
    year_principal = 0.0
    year_interest = 0.0

    while balance > 1e-6 and months_taken < max_months:
        months_taken += 1
        interest_for_month = balance * monthly_rate
        principal_for_month = min(balance, monthly_payment - interest_for_month)

        balance -= principal_for_month
        total_interest += interest_for_month
        year_principal += principal_for_month
        year_interest += interest_for_month

        if months_taken % 12 == 0 or balance <= 1e-6:
            yearly_schedule.append(
                {
                    "year": (months_taken - 1) // 12 + 1,
                    "principal_paid": round(year_principal, 2),
                    "interest_paid": round(year_interest, 2),
                    "remaining_balance": round(max(balance, 0.0), 2),
                }
            )
            year_principal = 0.0
            year_interest = 0.0

    return months_taken, total_interest, yearly_schedule


def _choose_strategy(interest_rate: float, dti_percent: float) -> tuple[str, str, str]:
    """Select repayment strategy, affordability tier, and actionable advice."""
    if dti_percent > 50:
        return (
            "Refinance / Tenure Optimization (Reduce Monthly Burden)",
            "High Strain",
            "Your EMI exceeds 50% of monthly income. Consider extending the loan term, "
            "refinancing to a lower rate, or consolidating high-cost debt before making extra payments.",
        )
    if dti_percent > 35:
        return (
            "Balanced Snowball & Budget Guardrails",
            "Moderate Strain",
            "Your EMI takes a notable share of your income (35–50%). Maintain an emergency buffer "
            "first and direct occasional bonuses toward principal reduction.",
        )
    if interest_rate >= 10:
        return (
            "Avalanche Method (Prioritize Highest-Interest Principal)",
            "Comfortable",
            "Your interest rate is relatively high while your EMI fits comfortably in your budget. "
            "Adding regular extra principal payments will yield substantial interest savings.",
        )
    if interest_rate == 0:
        return (
            "Standard Equal Installments (Invest Surplus Elsewhere)",
            "Comfortable",
            "With 0% interest, paying on schedule has no borrowing cost. Consider keeping surplus "
            "cash in an emergency fund or interest-bearing savings.",
        )
    return (
        "Accelerated Principal Payoff (Bi-Weekly / Extra EMI)",
        "Comfortable",
        "Your loan terms and income ratio look healthy. Adding a modest extra amount each month "
        "shortens your tenure and cuts total interest.",
    )


def get_best_strategy(
    loan_amount: float,
    interest_rate: float,
    monthly_income: float,
    term_years: int,
) -> dict:
    """Compute loan summary, affordability metrics, strategy advice, and payoff schedule."""
    if not all(math.isfinite(v) for v in (loan_amount, interest_rate, monthly_income)):
        raise ValueError("Loan amount, interest rate, and income must be finite numbers.")
    if loan_amount <= 0:
        raise ValueError("Loan amount must be greater than zero.")
    if interest_rate < 0:
        raise ValueError("Interest rate cannot be negative.")
    if monthly_income <= 0:
        raise ValueError("Monthly income must be greater than zero.")
    if term_years <= 0:
        raise ValueError("Loan term must be at least 1 year.")

    monthly_interest = (interest_rate / 100) / 12
    months = term_years * 12

    monthly_payment = _calculate_monthly_payment(loan_amount, monthly_interest, months)
    total_payment = monthly_payment * months
    total_interest = total_payment - loan_amount

    dti_percent = (monthly_payment / monthly_income) * 100
    strategy, affordability_label, advice = _choose_strategy(interest_rate, dti_percent)

    _, _, yearly_schedule = _simulate_payoff(
        loan_amount, monthly_interest, monthly_payment, months
    )

    # Suggest an affordable extra payment (10% of EMI, capped at 25% of remaining income)
    remaining_income = max(monthly_income - monthly_payment, 0.0)
    if interest_rate > 0 and dti_percent <= 45 and remaining_income > 0:
        suggested_extra = round(min(monthly_payment * 0.10, remaining_income * 0.25), 2)
    else:
        suggested_extra = 0.0

    if suggested_extra >= 1.0:
        accel_months, accel_interest, _ = _simulate_payoff(
            loan_amount,
            monthly_interest,
            monthly_payment + suggested_extra,
            months,
        )
        months_saved = max(months - accel_months, 0)
        interest_saved = max(total_interest - accel_interest, 0.0)
    else:
        accel_months = months
        months_saved = 0
        interest_saved = 0.0

    principal_percent = round((loan_amount / total_payment) * 100, 1) if total_payment else 100.0
    interest_percent = round(100.0 - principal_percent, 1)

    return {
        "loan_amount": round(loan_amount, 2),
        "interest_rate": round(interest_rate, 2),
        "monthly_income": round(monthly_income, 2),
        "term_years": term_years,
        "term_months": months,
        "monthly_payment": round(monthly_payment, 2),
        "total_payment": round(total_payment, 2),
        "total_interest": round(total_interest, 2),
        "dti_percent": round(dti_percent, 1),
        "affordability_label": affordability_label,
        "strategy": strategy,
        "advice": advice,
        "suggested_extra_payment": suggested_extra,
        "accelerated_months": accel_months,
        "months_saved": months_saved,
        "interest_saved": round(interest_saved, 2),
        "principal_percent": principal_percent,
        "interest_percent": interest_percent,
        "yearly_schedule": yearly_schedule,
    }
