import unittest
import json
from werkzeug.security import check_password_hash
from app import app
from database.db import get_connection, initialize_database
from database.student_models import (
    create_student,
    get_student_by_email,
    get_student_by_id,
    save_student_analysis,
    get_student_analyses,
    get_student_analysis_by_id,
    get_student_dashboard_stats
)


class StudentPlatformTestCase(unittest.TestCase):

    def setUp(self):
        # Configure app for testing
        app.config["TESTING"] = True
        app.config["SECRET_KEY"] = "test-secret-key-123"
        self.client = app.test_client()

        # Initialize schema
        initialize_database()

        # Use test email prefixes to keep test clean
        self.test_email_1 = "student_alpha@test.edu"
        self.test_email_2 = "student_beta@test.edu"

        # Clean any leftover test records
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM student_analyses WHERE student_id IN (SELECT id FROM students WHERE email IN (?, ?))",
                       (self.test_email_1, self.test_email_2))
        cursor.execute("DELETE FROM students WHERE email IN (?, ?)", (self.test_email_1, self.test_email_2))
        conn.commit()
        conn.close()

    def tearDown(self):
        # Clean up created test accounts
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM student_analyses WHERE student_id IN (SELECT id FROM students WHERE email IN (?, ?))",
                       (self.test_email_1, self.test_email_2))
        cursor.execute("DELETE FROM students WHERE email IN (?, ?)", (self.test_email_1, self.test_email_2))
        conn.commit()
        conn.close()

    def test_01_student_registration_and_password_hashing(self):
        """Test registration, input validation, and password hashing security."""
        # 1. Invalid registration: short name
        res = self.client.post("/register", data={
            "full_name": "A",
            "email": self.test_email_1,
            "password": "password123",
            "confirm_password": "password123"
        }, follow_redirects=True)
        self.assertIn(b"at least 2 characters", res.data)

        # 2. Invalid registration: password mismatch
        res = self.client.post("/register", data={
            "full_name": "Alex Student",
            "email": self.test_email_1,
            "password": "password123",
            "confirm_password": "different123"
        }, follow_redirects=True)
        self.assertIn(b"Passwords do not match", res.data)

        # 3. Successful registration
        res = self.client.post("/register", data={
            "full_name": "Alex Student",
            "email": self.test_email_1,
            "password": "securepassword123",
            "confirm_password": "securepassword123"
        }, follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Welcome, <span>Alex Student</span>", res.data)

        # Verify password in DB is hashed, NOT plain text
        student = get_student_by_email(self.test_email_1)
        self.assertIsNotNone(student)
        self.assertNotEqual(student["password_hash"], "securepassword123")
        self.assertTrue(check_password_hash(student["password_hash"], "securepassword123"))

        # 4. Duplicate email prevention
        with self.client.session_transaction() as sess:
            sess.clear()  # logout first

        res = self.client.post("/register", data={
            "full_name": "Another Student",
            "email": self.test_email_1,
            "password": "password456",
            "confirm_password": "password456"
        }, follow_redirects=True)
        self.assertIn(b"already registered", res.data)

    def test_02_student_login_and_logout(self):
        """Test student authentication, session persistence, and logout."""
        # Register a test student
        self.client.post("/register", data={
            "full_name": "Alex Student",
            "email": self.test_email_1,
            "password": "securepassword123",
            "confirm_password": "securepassword123"
        })

        # Logout
        self.client.get("/logout")

        # Wrong password
        res = self.client.post("/login", data={
            "email": self.test_email_1,
            "password": "wrongpassword"
        }, follow_redirects=True)
        self.assertIn(b"Invalid email or password", res.data)

        # Correct password
        res = self.client.post("/login", data={
            "email": self.test_email_1,
            "password": "securepassword123"
        }, follow_redirects=True)
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"Welcome, <span>Alex Student</span>", res.data)

        # Check session
        with self.client.session_transaction() as sess:
            self.assertIn("student_id", sess)
            self.assertEqual(sess["student_name"], "Alex Student")

        # Logout clears session
        self.client.get("/logout")
        with self.client.session_transaction() as sess:
            self.assertNotIn("student_id", sess)

    def test_03_protected_routes(self):
        """Test that unauthenticated access to dashboard/history redirects to login."""
        res = self.client.get("/dashboard")
        self.assertEqual(res.status_code, 302)
        self.assertIn("/login", res.headers["Location"])

        res = self.client.get("/history")
        self.assertEqual(res.status_code, 302)
        self.assertIn("/login", res.headers["Location"])

    def test_04_analysis_history_and_dashboard_stats(self):
        """Test saving similarity analyses, dashboard metrics, and privacy boundary."""
        # Log in as Student Alpha
        self.client.post("/register", data={
            "full_name": "Student Alpha",
            "email": self.test_email_1,
            "password": "password123",
            "confirm_password": "password123"
        })
        student_1 = get_student_by_email(self.test_email_1)
        s1_id = student_1["id"]

        # Run a real similarity analysis through the POST /similarity endpoint while logged in
        sim_res = self.client.post("/similarity", data={
            "title": "Smart Attendance Face Recognition",
            "description": "Student attendance system using facial recognition with Python and OpenCV.",
            "domain": "Education",
            "technologies": "Python, OpenCV, Machine Learning"
        }, follow_redirects=True)
        self.assertEqual(sim_res.status_code, 200)
        self.assertIn(b"Similarity Analysis", sim_res.data)

        # Verify that the analysis was automatically saved to Student Alpha's history
        analyses = get_student_analyses(s1_id)
        self.assertEqual(len(analyses), 1)
        saved_analysis = analyses[0]
        self.assertEqual(saved_analysis["title"], "Smart Attendance Face Recognition")
        self.assertEqual(saved_analysis["domain"], "Education")
        a1_id = saved_analysis["id"]

        # Verify dashboard stats
        stats = get_student_dashboard_stats(s1_id)
        self.assertEqual(stats["total"], 1)
        self.assertGreaterEqual(stats["high"] + stats["moderate"] + stats["low"], 1)
        self.assertEqual(len(stats["recent"]), 1)

        # Test dashboard page renders project
        dash_res = self.client.get("/dashboard")
        self.assertEqual(dash_res.status_code, 200)
        self.assertIn(b"Smart Attendance Face Recognition", dash_res.data)

        # Test history page lists project
        hist_res = self.client.get("/history")
        self.assertEqual(hist_res.status_code, 200)
        self.assertIn(b"Smart Attendance Face Recognition", hist_res.data)

        # Test opening analysis details
        detail_res = self.client.get(f"/history/{a1_id}")
        self.assertEqual(detail_res.status_code, 200)
        self.assertIn(b"Saved Analysis Record", detail_res.data)
        self.assertIn(b"Back to History", detail_res.data)

        # ----------------------------------------------------
        # TEST PRIVACY BOUNDARY: Student 2 cannot view Student 1's analysis
        # ----------------------------------------------------
        self.client.get("/logout")
        self.client.post("/register", data={
            "full_name": "Student Beta",
            "email": self.test_email_2,
            "password": "password123",
            "confirm_password": "password123"
        })

        # Student Beta attempts to access Student Alpha's analysis (a1_id)
        unauth_res = self.client.get(f"/history/{a1_id}")
        # Must return 404 (or access denied)
        self.assertEqual(unauth_res.status_code, 404)

        # Student Beta's dashboard should be empty (0 analyses)
        s2_obj = get_student_by_email(self.test_email_2)
        s2_stats = get_student_dashboard_stats(s2_obj["id"])
        self.assertEqual(s2_stats["total"], 0)
        self.assertEqual(len(s2_stats["recent"]), 0)


if __name__ == "__main__":
    unittest.main()
