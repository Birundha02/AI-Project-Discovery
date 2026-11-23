from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    session
)

from database.models import (
    get_all_projects,
    add_project
)

from database.mentor_models import (
    get_all_mentors,
    add_mentorship_request
)

from database.complaint_models import (
    add_public_problem,
    get_all_public_problems
)

from database.industry_models import (
    get_all_industries
)

from database.student_models import (
    get_student_bookmarked_project_ids
)

from ai.similarity_engine import (
    refresh_project_index
)


views = Blueprint(
    "views",
    __name__
)


# ==========================================
# PROJECT REPOSITORY
# ==========================================

@views.route("/repository")
def repository():

    projects = get_all_projects()

    student_id = session.get("student_id")
    bookmarked_ids = (
        get_student_bookmarked_project_ids(student_id)
        if student_id
        else set()
    )

    return render_template(
        "repository.html",
        projects=projects,
        bookmarked_ids=bookmarked_ids
    )


# ==========================================
# ADD NEW PROJECT
# ==========================================

@views.route(
    "/repository/add",
    methods=["GET", "POST"]
)
def add_new_project():

    if request.method == "POST":

        title = request.form.get(
            "title",
            ""
        ).strip()

        description = request.form.get(
            "description",
            ""
        ).strip()

        domain = request.form.get(
            "domain",
            ""
        ).strip()

        technologies = request.form.get(
            "technologies",
            ""
        ).strip()


        # Validate form

        if (
            not title
            or not description
            or not domain
            or not technologies
        ):

            return render_template(
                "add_project.html",
                error="Please fill in all fields."
            )


        # Add project to database

        add_project(
            title=title,
            description=description,
            domain=domain,
            technologies=technologies
        )


        # Refresh FAISS / AI index

        refresh_project_index()


        # Return to repository

        return redirect(
            url_for("views.repository")
        )


    return render_template(
        "add_project.html"
    )


# ==========================================
# MENTOR MODULE
# ==========================================

@views.route("/mentors")
def mentors():

    mentors = get_all_mentors()

    return render_template(
        "mentors.html",
        mentors=mentors
    )


# ==========================================
# MENTORSHIP REQUEST
# ==========================================

@views.route(
    "/mentors/<int:mentor_id>/request",
    methods=["GET", "POST"]
)
def request_mentor(mentor_id):

    mentors = get_all_mentors()

    mentor = next(
        (
            mentor
            for mentor in mentors
            if mentor["id"] == mentor_id
        ),
        None
    )


    if mentor is None:

        return "Mentor not found", 404


    if request.method == "POST":

        student_name = request.form.get(
            "student_name",
            ""
        ).strip()

        student_email = request.form.get(
            "student_email",
            ""
        ).strip()

        message = request.form.get(
            "message",
            ""
        ).strip()


        if (
            not student_name
            or not student_email
            or not message
        ):

            return render_template(
                "mentor_request.html",
                mentor=mentor,
                error="Please fill in all fields."
            )


        add_mentorship_request(
            student_name=student_name,
            student_email=student_email,
            mentor_id=mentor_id,
            message=message
        )


        return render_template(
            "mentor_request.html",
            mentor=mentor,
            success=(
                "Your mentorship request has "
                "been submitted successfully."
            )
        )


    return render_template(
        "mentor_request.html",
        mentor=mentor
    )


# ==========================================
# COMPLAINT BOX
# ==========================================

@views.route(
    "/complaint-box",
    methods=["GET", "POST"]
)
def complaint_box():

    if request.method == "POST":

        name = request.form.get(
            "name",
            ""
        ).strip()

        email = request.form.get(
            "email",
            ""
        ).strip()

        title = request.form.get(
            "title",
            ""
        ).strip()

        description = request.form.get(
            "description",
            ""
        ).strip()

        domain = request.form.get(
            "domain",
            ""
        ).strip()


        # Validate form

        if (
            not name
            or not email
            or not title
            or not description
            or not domain
        ):

            return render_template(
                "complaint_box.html",
                error="Please fill in all fields."
            )


        # Save problem

        add_public_problem(
            name=name,
            email=email,
            title=title,
            description=description,
            domain=domain
        )


        return render_template(
            "complaint_box.html",
            success=(
                "Your problem has been "
                "submitted successfully."
            )
        )


    return render_template(
        "complaint_box.html"
    )


# ==========================================
# PUBLIC PROBLEMS
# ==========================================

@views.route("/problems")
def public_problems():

    problems = get_all_public_problems()

    return render_template(
        "problems.html",
        problems=problems
    )


# ==========================================
# INDUSTRY SUGGESTIONS
# ==========================================

@views.route("/industries")
def industries():

    industries = get_all_industries()

    return render_template(
        "industries.html",
        industries=industries
    )