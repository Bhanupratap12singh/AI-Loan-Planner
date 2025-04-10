
from flask import Flask, render_template, request
from repayment_logic import get_best_strategy

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/calculate', methods=['POST'])
def calculate():
    loan_amount = float(request.form['loan_amount'])
    interest_rate = float(request.form['interest_rate'])
    monthly_income = float(request.form['monthly_income'])
    term_years = int(request.form['term_years'])

    result = get_best_strategy(loan_amount, interest_rate, monthly_income, term_years)

    return render_template('result.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
