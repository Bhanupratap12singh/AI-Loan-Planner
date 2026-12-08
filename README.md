# AI Loan Repayment Planner

A Flask web application and JSON API that calculates monthly loan payments (EMI), evaluates affordability against monthly income, recommends a tailored repayment strategy, estimates accelerated payoff savings, and generates a year-by-year amortization breakdown.

## Features

- **Loan & Affordability Summary:** Computes monthly EMI, total payment, total interest, principal-vs-interest ratio, and EMI-to-income ratio (`Comfortable`, `Moderate Strain`, or `High Strain`).
- **Dynamic Strategy Recommendation:** Adapts strategy advice (Refinance/Tenure Optimization, Balanced Snowball, Avalanche Method, or Accelerated Principal Payoff) to your interest rate and income burden.
- **Payoff Acceleration Estimate:** Estimates months and interest saved when adding an affordable extra monthly payment.
- **Year-by-Year Amortization Schedule:** Displays annual principal paid, interest paid, and remaining balance.
- **Input Validation & JSON API:** Server-side validation with preserved form inputs plus a `POST /api/calculate` endpoint.

## Project Structure

```text
AI-Loan-Planner/
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions test workflow
├── static/
│   └── style.css               # Responsive application styles
├── templates/
│   ├── index.html              # Loan input form
│   └── result.html             # Strategy, acceleration & schedule view
├── tests/
│   ├── test_app.py             # Flask route and API tests
│   └── test_repayment_logic.py # Core calculation & strategy unit tests
├── app.py                      # Flask application, routes, and API
├── repayment_logic.py          # Loan calculation, affordability & schedule logic
├── requirements.txt            # Python dependencies
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.9+
- `pip`

### Installation & Running Locally

1. Clone the repository:

   ```bash
   git clone https://github.com/Bhanupratap12singh/AI-Loan-Planner.git
   cd AI-Loan-Planner
   ```

2. Create and activate a virtual environment:

   ```bash
   # Windows (PowerShell)
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the Flask server:

   ```bash
   python app.py
   ```

   Optional environment variables:
   - `FLASK_DEBUG=true` to enable debug mode during local development
   - `PORT=5000` to customize the listening port

5. Open your browser and visit `http://127.0.0.1:5000`.

### JSON API

Send a `POST` request to `/api/calculate`:

```json
{
  "loan_amount": 100000,
  "interest_rate": 12,
  "monthly_income": 50000,
  "term_years": 1
}
```

## Running Tests

```bash
python -m unittest discover -s tests -v
```

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
