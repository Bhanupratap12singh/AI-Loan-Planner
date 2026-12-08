import math
import unittest

from repayment_logic import get_best_strategy


class TestRepaymentLogic(unittest.TestCase):
    def test_standard_high_interest_loan(self):
        result = get_best_strategy(
            loan_amount=100000.0,
            interest_rate=12.0,
            monthly_income=50000.0,
            term_years=1,
        )

        self.assertEqual(result["monthly_payment"], 8884.88)
        self.assertEqual(result["total_payment"], 106618.55)
        self.assertEqual(result["total_interest"], 6618.55)
        self.assertEqual(result["affordability_label"], "Comfortable")
        self.assertIn("Avalanche Method", result["strategy"])
        self.assertGreater(result["suggested_extra_payment"], 0)
        self.assertGreater(result["interest_saved"], 0)
        self.assertEqual(len(result["yearly_schedule"]), 1)
        self.assertEqual(result["yearly_schedule"][0]["remaining_balance"], 0.0)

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
        self.assertEqual(result["suggested_extra_payment"], 0.0)
        self.assertEqual(result["months_saved"], 0)
        self.assertEqual(result["interest_saved"], 0.0)

    def test_high_dti_strategy(self):
        result = get_best_strategy(
            loan_amount=500000.0,
            interest_rate=10.0,
            monthly_income=15000.0,
            term_years=3,
        )

        self.assertEqual(result["affordability_label"], "High Strain")
        self.assertIn("Refinance", result["strategy"])
        self.assertGreater(result["dti_percent"], 50.0)
        self.assertEqual(len(result["yearly_schedule"]), 3)

    def test_moderate_dti_strategy(self):
        result = get_best_strategy(
            loan_amount=200000.0,
            interest_rate=9.0,
            monthly_income=15000.0,
            term_years=3,
        )

        self.assertEqual(result["affordability_label"], "Moderate Strain")
        self.assertIn("Balanced Snowball", result["strategy"])

    def test_invalid_inputs_raise_value_error(self):
        with self.assertRaises(ValueError):
            get_best_strategy(0, 10.0, 50000.0, 2)
        with self.assertRaises(ValueError):
            get_best_strategy(100000.0, -1.0, 50000.0, 2)
        with self.assertRaises(ValueError):
            get_best_strategy(100000.0, 10.0, 0, 2)
        with self.assertRaises(ValueError):
            get_best_strategy(100000.0, 10.0, 50000.0, 0)
        with self.assertRaises(ValueError):
            get_best_strategy(math.nan, 10.0, 50000.0, 2)


if __name__ == "__main__":
    unittest.main()
