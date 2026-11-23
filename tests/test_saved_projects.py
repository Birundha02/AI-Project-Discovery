import unittest
from app import app
from database.db import get_connection, initialize_database
from database.student_models import (
    create_student,
    get_student_by_email,
    add_bookmark,
    remove_bookmark,
    get_saved_projects_by_student,
    get_student_bookmarked_project_ids,
    is_project_bookmarked
)
from database.models import get_all_projects


class SavedProjectsTestCase(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        app.config["SECRET_KEY"] = "test-secret-key-bookmarks"
        self.client = app.test_client()

        initialize_database()

        self.email_a = "bookmark_student_a@test.edu"
        self.email_b = "bookmark_student_b@test.edu"

        self._cleanup()

        # Register two test students
        self.student_a_id = create_student("Student A", self.email_a, "hashed_pw_a")
        self.student_b_id = create_student("Student B", self.email_b, "hashed_pw_b")

        # Fetch existing repository projects to use in tests
        projects = get_all_projects()
        self.assertTrue(len(projects) >= 2, "Test requires at least 2 projects in the repository")
        self.proj_1_id = projects[0]["id"]
        self.proj_1_title = projects[0]["title"]
        self.proj_2_id = projects[1]["id"]
        self.proj_2_title = projects[1]["title"]

    def tearDown(self):
        self._cleanup()

    def _cleanup(self):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            DELETE FROM saved_projects
            WHERE student_id IN (
                SELECT id FROM students WHERE email IN (?, ?)
            )
        """, (self.email_a, self.email_b))
        cursor.execute("DELETE FROM students WHERE email IN (?, ?)", (self.email_a, self.email_b))
        conn.commit()
        conn.close()

    def _login(self, email):
        with self.client.session_transaction() as sess:
            student = get_student_by_email(email)
            sess["student_id"] = student["id"]
            sess["student_name"] = student["full_name"]
            sess["student_email"] = student["email"]

    def _logout(self):
        with self.client.session_transaction() as sess:
            sess.clear()

    # ---------------------------------------------------------
    # TEST 1: Unauthenticated access control
    # ---------------------------------------------------------
    def test_unauthenticated_access_redirects_to_login(self):
        """Unauthenticated user accessing /saved-projects or bookmark endpoints must be redirected to login."""
        self._logout()

        # Accessing saved projects page
        res = self.client.get("/saved-projects")
        self.assertEqual(res.status_code, 302)
        self.assertIn("/login", res.headers["Location"])

        # Attempting to bookmark
        res = self.client.post(f"/bookmark/{self.proj_1_id}")
        self.assertEqual(res.status_code, 302)
        self.assertIn("/login", res.headers["Location"])

        # Attempting to remove bookmark
        res = self.client.post(f"/bookmark/remove/{self.proj_1_id}")
        self.assertEqual(res.status_code, 302)
        self.assertIn("/login", res.headers["Location"])

    # ---------------------------------------------------------
    # TEST 2: Bookmark creation & duplicate prevention
    # ---------------------------------------------------------
    def test_bookmark_project_and_prevent_duplicates(self):
        """Logged-in student can bookmark a project, and duplicates are strictly prevented."""
        self._login(self.email_a)

        # Bookmark project 1
        res = self.client.post(f"/bookmark/{self.proj_1_id}", follow_redirects=True)
        self.assertEqual(res.status_code, 200)

        # Verify in database
        self.assertTrue(is_project_bookmarked(self.student_a_id, self.proj_1_id))
        bookmarked_ids = get_student_bookmarked_project_ids(self.student_a_id)
        self.assertIn(self.proj_1_id, bookmarked_ids)

        # Attempt duplicate bookmarking
        res_dup = self.client.post(f"/bookmark/{self.proj_1_id}", follow_redirects=True)
        self.assertEqual(res_dup.status_code, 200)

        # Verify only one row exists in database table
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM saved_projects WHERE student_id = ? AND project_id = ?",
                       (self.student_a_id, self.proj_1_id))
        count = cursor.fetchone()[0]
        conn.close()
        self.assertEqual(count, 1, "Duplicate bookmark was erroneously created in saved_projects")

    # ---------------------------------------------------------
    # TEST 3: Display on Saved Projects page
    # ---------------------------------------------------------
    def test_saved_projects_page_displays_bookmarked_projects(self):
        """Saved Projects page displays student's bookmarked projects."""
        self._login(self.email_a)

        # Initially empty
        res = self.client.get("/saved-projects")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"No Saved Projects Yet", res.data)

        # Bookmark project 1
        add_bookmark(self.student_a_id, self.proj_1_id)

        # Page now displays the project
        res = self.client.get("/saved-projects")
        self.assertEqual(res.status_code, 200)
        self.assertIn(self.proj_1_title.encode(), res.data)
        self.assertIn(b"Remove Bookmark", res.data)

    # ---------------------------------------------------------
    # TEST 4: Bookmark removal
    # ---------------------------------------------------------
    def test_remove_bookmark(self):
        """Student can successfully remove a bookmark."""
        self._login(self.email_a)

        # Add bookmark
        add_bookmark(self.student_a_id, self.proj_1_id)
        self.assertTrue(is_project_bookmarked(self.student_a_id, self.proj_1_id))

        # Remove bookmark via endpoint
        res = self.client.post(f"/bookmark/remove/{self.proj_1_id}", follow_redirects=True)
        self.assertEqual(res.status_code, 200)

        # Verify removed
        self.assertFalse(is_project_bookmarked(self.student_a_id, self.proj_1_id))
        saved = get_saved_projects_by_student(self.student_a_id)
        self.assertEqual(len(saved), 0)

    # ---------------------------------------------------------
    # TEST 5: Strict privacy isolation between students
    # ---------------------------------------------------------
    def test_privacy_isolation_between_students(self):
        """Student A cannot view or modify Student B's bookmarks."""
        # Student A bookmarks Project 1
        add_bookmark(self.student_a_id, self.proj_1_id)

        # Student B bookmarks Project 2
        add_bookmark(self.student_b_id, self.proj_2_id)

        # Check Student A's view
        self._login(self.email_a)
        res_a = self.client.get("/saved-projects")
        self.assertIn(self.proj_1_title.encode(), res_a.data)
        self.assertNotIn(self.proj_2_title.encode(), res_a.data)

        # Student A attempts to delete Student B's bookmark (Project 2)
        self.client.post(f"/bookmark/remove/{self.proj_2_id}")

        # Verify Student B's bookmark for Project 2 was NOT deleted!
        self.assertTrue(is_project_bookmarked(self.student_b_id, self.proj_2_id))

        # Check Student B's view
        self._login(self.email_b)
        res_b = self.client.get("/saved-projects")
        self.assertIn(self.proj_2_title.encode(), res_b.data)
        self.assertNotIn(self.proj_1_title.encode(), res_b.data)

    # ---------------------------------------------------------
    # TEST 6: Repository and Dashboard UI integration
    # ---------------------------------------------------------
    def test_repository_and_dashboard_integration(self):
        """Repository shows bookmark status, and dashboard links to Saved Projects."""
        self._login(self.email_a)

        # Bookmark project 1
        add_bookmark(self.student_a_id, self.proj_1_id)

        # Visit repository
        res_repo = self.client.get("/repository")
        self.assertEqual(res_repo.status_code, 200)
        self.assertIn(b"Saved", res_repo.data)

        # Visit dashboard
        res_dash = self.client.get("/dashboard")
        self.assertEqual(res_dash.status_code, 200)
        self.assertIn(b"SAVED PROJECTS", res_dash.data)
        self.assertIn(b"/saved-projects", res_dash.data)

        # Check navbar in any page includes Saved Projects link
        self.assertIn(b"/saved-projects", res_dash.data)
        self.assertIn(b"Saved Projects", res_dash.data)


if __name__ == "__main__":
    unittest.main()
