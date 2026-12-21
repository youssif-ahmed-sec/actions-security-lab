import unittest
from app import app, calculate_operations


class TestMathApp(unittest.TestCase):
    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_get_home_page(self):
        """GET request should load the calculator form."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Two-Number Math Calculator", response.data)

    def test_valid_math_operations(self):
        """POST with valid numbers should return all calculated values."""
        response = self.client.post("/", data={"num1": "10", "num2": "3"})
        self.assertEqual(response.status_code, 200)
        body = response.data.decode("utf-8")

        self.assertIn("13.0", body)       # Sum
        self.assertIn("7.0", body)        # Difference
        self.assertIn("30.0", body)       # Product
        self.assertIn("1000.0", body)     # Power
        self.assertIn("3.333333", body)   # Quotient
        self.assertIn("3.0", body)        # Floor Division
        self.assertIn("1.0", body)        # Modulo

    def test_division_by_zero(self):
        """POST with num2=0 should handle division by zero gracefully."""
        response = self.client.post("/", data={"num1": "5", "num2": "0"})
        self.assertEqual(response.status_code, 200)
        body = response.data.decode("utf-8")

        self.assertIn("Undefined (division by zero)", body)
        self.assertIn("5.0", body)   # Sum & Difference still work
        self.assertIn("0.0", body)   # Product

    def test_invalid_input(self):
        """POST with non-numeric input should show an error message."""
        response = self.client.post("/", data={"num1": "abc", "num2": "2"})
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Please enter valid numbers.", response.data)

    def test_calculate_operations_helper(self):
        """Direct unit test for the calculation helper function."""
        res = calculate_operations(6, 2)
        self.assertEqual(res["Sum (a + b)"], 8)
        self.assertEqual(res["Difference (a - b)"], 4)
        self.assertEqual(res["Product (a * b)"], 12)
        self.assertEqual(res["Quotient (a / b)"], 3.0)
        self.assertEqual(res["Floor Division (a // b)"], 3)
        self.assertEqual(res["Modulo (a % b)"], 0)
        self.assertEqual(res["Power (a ^ b)"], 36)


if __name__ == "__main__":
    unittest.main()
