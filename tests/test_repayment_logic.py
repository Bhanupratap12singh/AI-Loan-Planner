import unittest

from repayment_logic import get_best_strategy


class TestRepaymentLogic(unittest.TestCase):
    def test_standard_loan_calculation(self):
        result = get_best_strategy(
            loan_amount=100000.0,
            interest_rate=12.0,
            monthly_income=50000.0,
            term_years=1,
        )

        self.assertEqual(result["monthly_payment"], 8884.88)
        self.assertEqual(result["total_payment"], 106618.55)
        self.assertEqual(result["total_interest"], 6618.55)
        self.assertEqual(
            result["strategy"],
            "Avalanche Method (Pay highest interest first)",
        )

    def test_zero_interest_loan(self):
        result = get_best_strategy(
            loan_amount=12000.0,
            interest_rate=0.0,
            monthly_income=30000.0,
            term_years=1,
        )

        self.assertEqual(result["monthly_payment"], 1000.0)
        self.assertEqual(result["total_payment"], 12000.0)
        self.assertEqual(result["total_interest"], 0.0)


if __name__ == "__main__":
    unittest.main()
