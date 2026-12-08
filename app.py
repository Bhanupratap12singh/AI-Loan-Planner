"""Flask web application for the AI Loan Repayment Planner."""

import os

from flask import Flask, jsonify, render_template, request

from repayment_logic import get_best_strategy

app = Flask(__name__)


def _parse_loan_inputs(payload: dict) -> tuple[float, float, float, int]:
    """Extract and validate numeric loan inputs from a form or JSON payload."""
    required_fields = ("loan_amount", "interest_rate", "monthly_income", "term_years")
    missing = [field for field in required_fields if payload.get(field) in (None, "")]
    if missing:
        raise ValueError(f"Missing required field(s): {', '.join(missing)}.")

    try:
        if any(isinstance(payload[f], bool) for f in required_fields):
            raise ValueError("Boolean values are not valid loan inputs.")
        raw_term = payload["term_years"]
        if isinstance(raw_term, float) and not raw_term.is_integer():
            raise ValueError("Loan term must be a whole number of years.")
        loan_amount = float(payload["loan_amount"])
        interest_rate = float(payload["interest_rate"])
        monthly_income = float(payload["monthly_income"])
        term_years = int(raw_term)
    except (TypeError, ValueError) as exc:
        msg = str(exc) if "must be" in str(exc) or "Boolean" in str(exc) else "Please enter valid numeric values for all fields."
        raise ValueError(msg) from exc

    return loan_amount, interest_rate, monthly_income, term_years


@app.route("/")
def index():
    return render_template("index.html", error=None, form_data={})


@app.route("/calculate", methods=["POST"])
def calculate():
    form_data = {
        "loan_amount": request.form.get("loan_amount", ""),
        "interest_rate": request.form.get("interest_rate", ""),
        "monthly_income": request.form.get("monthly_income", ""),
        "term_years": request.form.get("term_years", ""),
    }
    try:
        loan_amount, interest_rate, monthly_income, term_years = _parse_loan_inputs(request.form)
        result = get_best_strategy(loan_amount, interest_rate, monthly_income, term_years)
    except ValueError as exc:
        return render_template("index.html", error=str(exc), form_data=form_data), 400

    return render_template("result.html", result=result)


@app.route("/api/calculate", methods=["POST"])
def api_calculate():
    payload = request.get_json(silent=True) or {}
    try:
        loan_amount, interest_rate, monthly_income, term_years = _parse_loan_inputs(payload)
        result = get_best_strategy(loan_amount, interest_rate, monthly_income, term_years)
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400

    return jsonify(result), 200


if __name__ == "__main__":
    debug_mode = os.getenv("FLASK_DEBUG", "false").lower() in ("1", "true", "yes")
    port = int(os.getenv("PORT", "5000"))
    app.run(debug=debug_mode, port=port)
