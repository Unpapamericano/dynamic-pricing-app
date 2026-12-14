import unittest

from api import app


class PricingContractTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_synthetic_reference_case(self):
        response = self.client.get("/api/dynamic_price?product_id=3&user_history=8")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), {
            "message": "Predicted dynamic price for Product 3: $30.89",
        })

    def test_repeatable_prediction(self):
        url = "/api/dynamic_price?product_id=1&user_history=10"
        self.assertEqual(self.client.get(url).get_json(), self.client.get(url).get_json())

    def test_invalid_queries(self):
        for query in ("", "product_id=3", "product_id=x&user_history=8",
                      "product_id=3&product_id=4&user_history=8", "product_id=3&user_history=1.5", "product_id=3&user_history=",
                      "product_id=" + "9" * 400 + "&user_history=8"):
            with self.subTest(query=query):
                response = self.client.get("/api/dynamic_price?" + query)
                self.assertEqual(response.status_code, 400)
                self.assertIn("error", response.get_json())

    def test_unsupported_method(self):
        self.assertEqual(self.client.post("/api/dynamic_price").status_code, 405)


if __name__ == "__main__":
    unittest.main()
