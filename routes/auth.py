import re
import json
from functools import wraps
from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session,
    abort,
    jsonify
)
from werkzeug.security import generate_password_hash, check_password_hash

from database.student_models import (
    create_student,
    get_student_by_email,
    get_student_by_id,
    get_student_analyses,
    get_student_analysis_by_id,
    get_student_dashboard_stats,
    add_bookmark,
    remove_bookmark,
    get_saved_projects_by_student
)


auth = Blueprint("auth", __name__)

EMAIL_REGEX = r"^[\w\.-]+@[\w\.-]+\.\w+$"


def login_required(f):
    """
    Decorator to ensure route is only accessible to authenticated students.
    """
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get("student_id"):
            return redirect(url_for("auth.login", next=request.path))
        return f(*args, **kwargs)
    return decorated_function


# ==========================================
# STUDENT REGISTRATION
# ==========================================

@auth.route("/register", methods=["GET", "POST"])
def register():
    # If already logged in, redirect to dashboard
    if session.get("student_id"):
        return redirect(url_for("auth.dashboard"))

    if request.method == "POST":
        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        # Server-side validation
        if not full_name:
            return render_template(
                "register.html",
                error="Please enter your full name.",
                full_name=full_name,
                email=email
            )

        if len(full_name) < 2:
            return render_template(
                "register.html",
                error="Full name must be at least 2 characters long.",
                full_name=full_name,
                email=email
            )

        if not email or not re.match(EMAIL_REGEX, email):
            return render_template(
                "register.html",
                error="Please provide a valid email address.",
                full_name=full_name,
                email=email
            )

        if not password or len(password) < 6:
            return render_template(
                "register.html",
                error="Password must be at least 6 characters long.",
                full_name=full_name,
                email=email
            )

        if password != confirm_password:
            return render_template(
                "register.html",
                error="Passwords do not match. Please re-enter.",
                full_name=full_name,
                email=email
            )

        # Check for duplicate email
        existing_student = get_student_by_email(email)
        if existing_student:
            return render_template(
                "register.html",
                error="An account with this email address is already registered.",
                full_name=full_name,
                email=email
            )

        # Hash password securely
        password_hash = generate_password_hash(password)

        # Create student in database
        student_id = create_student(
            full_name=full_name,
            email=email,
            password_hash=password_hash
        )

        if not student_id:
            return render_template(
                "register.html",
                error="Could not register account. Email might already exist.",
                full_name=full_name,
                email=email
            )

        # Establish secure session
        session.clear()
        session["student_id"] = student_id
        session["student_name"] = full_name
        session["student_email"] = email

        return redirect(url_for("auth.dashboard"))

    return render_template("register.html")


# ==========================================
# STUDENT LOGIN
# ==========================================

@auth.route("/login", methods=["GET", "POST"])
def login():
    # If already logged in, redirect to dashboard
    if session.get("student_id"):
        return redirect(url_for("auth.dashboard"))

    next_url = request.args.get("next", "")

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        next_target = request.form.get("next", "").strip()

        if not email or not password:
            return render_template(
                "login.html",
                error="Please enter both email and password.",
                email=email,
                next=next_target
            )

        student = get_student_by_email(email)

        if not student or not check_password_hash(student["password_hash"], password):
            return render_template(
                "login.html",
                error="Invalid email or password. Please try again.",
                email=email,
                next=next_target
            )

        # Set session
        session.clear()
        session["student_id"] = student["id"]
        session["student_name"] = student["full_name"]
        session["student_email"] = student["email"]

        # Validate next_target to prevent open redirect
        if next_target and next_target.startswith("/"):
            return redirect(next_target)

        return redirect(url_for("auth.dashboard"))

    return render_template("login.html", next=next_url)


# ==========================================
# STUDENT LOGOUT
# ==========================================

@auth.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("home"))


# ==========================================
# STUDENT DASHBOARD
# ==========================================

@auth.route("/dashboard")
@login_required
def dashboard():
    student_id = session["student_id"]
    stats = get_student_dashboard_stats(student_id)

    return render_template(
        "dashboard.html",
        student_name=session.get("student_name", "Student"),
        student_email=session.get("student_email", ""),
        stats=stats
    )


# ==========================================
# PERSONAL ANALYSIS HISTORY
# ==========================================

@auth.route("/history")
@login_required
def history():
    student_id = session["student_id"]
    analyses = get_student_analyses(student_id)

    return render_template(
        "history.html",
        analyses=analyses
    )


# ==========================================
# VIEW SAVED ANALYSIS DETAILS
# ==========================================

@auth.route("/history/<int:analysis_id>")
@login_required
def view_history_detail(analysis_id):
    student_id = session["student_id"]

    # Strictly fetch by both analysis_id and student_id
    analysis = get_student_analysis_by_id(analysis_id, student_id)

    if not analysis:
        # Prevents IDOR / cross-student history snooping
        abort(404, description="Analysis record not found or access denied.")

    try:
        results = json.loads(analysis["results_json"])
    except (ValueError, TypeError):
        results = []

    return render_template(
        "results.html",
        title=analysis["title"],
        results=results,
        from_history=True,
        analysis_id=analysis["id"],
        analysis_date=analysis["created_at"],
        analysis_risk=analysis["risk_level"],
        analysis_score=analysis["hybrid_score"]
    )


# ==========================================
# SAVED PROJECTS (BOOKMARKS)
# ==========================================

@auth.route("/saved-projects")
@login_required
def saved_projects():
    """
    Display all bookmarked projects for the currently logged-in student.
    Unauthenticated users are automatically redirected to /login by @login_required.
    """
    student_id = session["student_id"]
    projects = get_saved_projects_by_student(student_id)

    return render_template(
        "saved_projects.html",
        projects=projects
    )


@auth.route("/bookmark/<int:project_id>", methods=["POST"])
def bookmark_project(project_id):
    """
    Bookmark a project for the logged-in student.
    Redirects unauthenticated users to login with return target.
    """
    if not session.get("student_id"):
        return redirect(url_for("auth.login", next=url_for("views.repository")))

    student_id = session["student_id"]
    success = add_bookmark(student_id, project_id)

    # Support AJAX if called asynchronously
    if request.is_json or request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return jsonify({"success": success, "bookmarked": True, "project_id": project_id})

    # Fallback to referrer or repository page
    return redirect(request.referrer or url_for("views.repository"))


@auth.route("/bookmark/remove/<int:project_id>", methods=["POST"])
def unbookmark_project(project_id):
    """
    Remove a bookmark for the logged-in student.
    Only allows removing bookmarks belonging to the current session student.
    """
    if not session.get("student_id"):
        return redirect(url_for("auth.login"))

    student_id = session["student_id"]
    success = remove_bookmark(student_id, project_id)

    # Support AJAX if called asynchronously
    if request.is_json or request.headers.get("X-Requested-With") == "XMLHttpRequest":
        return jsonify({"success": success, "bookmarked": False, "project_id": project_id})

    # Fallback to referrer or saved projects page
    return redirect(request.referrer or url_for("auth.saved_projects"))
