import unittest

from app import app


class TestFlaskApp(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_index_page_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"AI Loan Repayment Planner", response.data)

    def test_calculate_form_success(self):
        response = self.client.post(
            "/calculate",
            data={
                "loan_amount": "100000",
                "interest_rate": "12",
                "monthly_income": "50000",
                "term_years": "1",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"8,884.88", response.data)
        self.assertIn(b"Year-by-Year Amortization", response.data)

    def test_calculate_form_validation_error(self):
        response = self.client.post(
            "/calculate",
            data={
                "loan_amount": "-100",
                "interest_rate": "12",
                "monthly_income": "50000",
                "term_years": "1",
            },
        )
        self.assertEqual(response.status_code, 400)
        self.assertIn(b"Loan amount must be greater than zero.", response.data)

    def test_api_calculate_success_and_error(self):
        ok_resp = self.client.post(
            "/api/calculate",
            json={
                "loan_amount": 100000,
                "interest_rate": 12,
                "monthly_income": 50000,
                "term_years": 1,
            },
        )
        self.assertEqual(ok_resp.status_code, 200)
        data = ok_resp.get_json()
        self.assertEqual(data["monthly_payment"], 8884.88)

        bad_resp = self.client.post(
            "/api/calculate",
            json={
                "loan_amount": 100000,
                "interest_rate": 12,
                "monthly_income": 50000,
                "term_years": 1.5,
            },
        )
        self.assertEqual(bad_resp.status_code, 400)
        self.assertIn("error", bad_resp.get_json())


if __name__ == "__main__":
    unittest.main()
