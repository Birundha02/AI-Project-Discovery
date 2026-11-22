import unittest
from app import app


class WebPlatformSmokeTests(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.client = app.test_client()

    def test_public_routes(self):
        """Smoke test all primary public web endpoints."""
        endpoints = [
            ("/", 200, b"Project Discovery AI"),
            ("/similarity", 200, b"Similarity"),
            ("/repository", 200, b"Repository"),
            ("/mentors", 200, b"Mentors"),
            ("/industries", 200, b"Industries"),
            ("/problems", 200, b"Problems"),
            ("/complaint-box", 200, b"Problem"),
            ("/login", 200, b"Sign In"),
            ("/register", 200, b"Create Your"),
        ]

        for route, expected_code, expected_snippet in endpoints:
            with self.subTest(route=route):
                res = self.client.get(route)
                self.assertEqual(res.status_code, expected_code, f"Failed for route {route}")
                self.assertIn(expected_snippet, res.data, f"Snippet missing on {route}")


if __name__ == "__main__":
    unittest.main()
