import os
import json
from flask import Flask, render_template, request, session

from ai.similarity_engine import check_similarity
from routes.views import views
from routes.auth import auth
from database.student_models import save_student_analysis

app = Flask(__name__)
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "project-discovery-ai-secret-key-2026"
)

# Secure cookie configuration
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

app.register_blueprint(views)
app.register_blueprint(auth)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/similarity", methods=["GET", "POST"])
def similarity():

    if request.method == "POST":

        title = request.form.get(
            "title", ""
        ).strip()

        description = request.form.get(
            "description", ""
        ).strip()

        domain = request.form.get(
            "domain", ""
        ).strip()

        technologies = request.form.get(
            "technologies", ""
        ).strip()


        # -------------------------------
        # Validate input
        # -------------------------------

        if not title or not description or not domain or not technologies:

            return render_template(
                "similarity.html",
                error="Please fill in all fields."
            )


        # -------------------------------
        # Run AI similarity engine
        # -------------------------------

        results = check_similarity(

            title=title,

            description=description,

            domain=domain,

            technologies=technologies,

            top_k=5
        )

        # -------------------------------
        # Save to Student History if logged in
        # -------------------------------
        if session.get("student_id") and results:
            top_result = results[0]
            try:
                save_student_analysis(
                    student_id=session["student_id"],
                    title=title,
                    domain=domain,
                    technologies=technologies,
                    description=description,
                    hybrid_score=top_result.get("hybrid_score", 0.0),
                    risk_level=top_result.get("risk", "LOW"),
                    results_json=json.dumps(results, default=str)
                )
            except Exception as e:
                # Log error but do not break user experience
                print(f"Warning: Failed to save analysis history: {e}")


        # -------------------------------
        # Display results
        # -------------------------------

        return render_template(

            "results.html",

            title=title,

            results=results
        )


    return render_template(
        "similarity.html"
    )


if __name__ == "__main__":

    app.run(
        debug=True
    )