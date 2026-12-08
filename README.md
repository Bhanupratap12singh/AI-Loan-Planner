# AI Loan Repayment Planner

A lightweight Flask web application that calculates monthly loan payments, total repayment amount, total interest, and suggests a repayment strategy based on loan details and monthly income.

## Features

- Clean web form for entering loan amount, annual interest rate, monthly income, and loan term (in years)
- Calculates monthly payment (EMI), total payment, and total interest (including zero-interest loans)
- Displays a recommended repayment strategy (`Avalanche Method`)

## Project Structure

```text
AI-Loan-Planner/
├── app.py                  # Flask application and routes
├── repayment_logic.py      # Loan calculation and strategy logic
├── requirements.txt        # Python dependencies
├── static/
│   └── style.css           # Application stylesheet
├── templates/
│   ├── index.html          # Loan input form
│   └── result.html         # Calculation results page
├── tests/
│   └── test_repayment_logic.py
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.8+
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
   python -m venv venv
   .\venv\Scripts\Activate.ps1

   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the Flask development server:

   ```bash
   python app.py
   ```

5. Open your browser and visit `http://127.0.0.1:5000`.

## Running Tests

```bash
python -m unittest discover -s tests -v
```

## License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.
