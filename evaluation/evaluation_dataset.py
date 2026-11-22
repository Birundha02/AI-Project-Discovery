"""
Controlled Evaluation Dataset for AI Project Similarity Engine.

ACADEMIC DISCLAIMER:
The expected matching projects and similarity risk categories defined below are
manually curated benchmark pairs designed specifically to evaluate the retrieval
and ranking performance of this academic prototype.

They DO NOT represent scientifically validated ground truth, and high similarity
must NOT be interpreted as proof of plagiarism, copying, or academic misconduct.
"""

EVALUATION_CASES = [
    {
        "id": 1,
        "name": "Face Recognition Attendance",
        "query": {
            "title": "AI Based Student Attendance System",
            "description": (
                "A smart student attendance system that uses facial recognition "
                "to automatically identify students and record attendance."
            ),
            "domain": "Education",
            "technologies": "Python, Machine Learning, Computer Vision"
        },
        "expected_project": "Smart Attendance Using Face Recognition",
        "expected_risk": "HIGH"
    },
    {
        "id": 2,
        "name": "QR Based Attendance",
        "query": {
            "title": "QR Based Student Attendance Platform",
            "description": (
                "A digital attendance system that allows students to record "
                "attendance using QR codes and provides automated attendance tracking."
            ),
            "domain": "Education",
            "technologies": "Python, Web Development, QR Code"
        },
        "expected_project": "QR Based Student Attendance",
        "expected_risk": "HIGH"
    },
    {
        "id": 3,
        "name": "Crop Health Monitoring",
        "query": {
            "title": "AI Crop Health Monitoring System",
            "description": (
                "An intelligent agriculture system that monitors crop conditions "
                "and uses artificial intelligence to identify crop health problems "
                "at an early stage."
            ),
            "domain": "Agriculture",
            "technologies": "Python, Machine Learning, Computer Vision"
        },
        "expected_project": "Crop Disease Detection",
        "expected_risk": "MODERATE"
    },
    {
        "id": 4,
        "name": "Healthcare AI Assistant",
        "query": {
            "title": "AI Medical Assistance Platform",
            "description": (
                "An artificial intelligence platform that provides digital assistance "
                "to users for healthcare-related queries and medical information."
            ),
            "domain": "Healthcare",
            "technologies": "Python, Machine Learning, Natural Language Processing"
        },
        "expected_project": "AI Healthcare Chatbot",
        "expected_risk": "MODERATE"
    },
    {
        "id": 5,
        "name": "Renewable Energy Monitoring",
        "query": {
            "title": "Smart Renewable Energy Monitoring",
            "description": (
                "A smart system for monitoring electricity generation and energy "
                "consumption using sensors and data analytics to improve energy efficiency."
            ),
            "domain": "Energy",
            "technologies": "IoT, Python, Data Analytics"
        },
        "expected_project": "Smart Energy Monitoring",
        "expected_risk": "MODERATE"
    },
    {
        "id": 6,
        "name": "Waste Collection System",
        "query": {
            "title": "Smart Waste Collection System",
            "description": (
                "An IoT-based waste management system that monitors waste levels "
                "and helps optimize waste collection activities."
            ),
            "domain": "Environment",
            "technologies": "IoT, Python, Machine Learning"
        },
        "expected_project": "Smart Waste Management",
        "expected_risk": "HIGH"
    },
    {
        "id": 7,
        "name": "Student Academic Prediction",
        "query": {
            "title": "Intelligent Student Academic Prediction",
            "description": (
                "A machine learning system that analyzes student academic information "
                "and predicts future academic performance to identify students who may need support."
            ),
            "domain": "Education",
            "technologies": "Python, Machine Learning, Data Analytics"
        },
        "expected_project": "Student Performance Prediction",
        "expected_risk": "HIGH"
    },
    {
        "id": 8,
        "name": "Online Examination System",
        "query": {
            "title": "Secure Online Examination System",
            "description": (
                "An online examination platform that uses automated monitoring "
                "techniques to improve examination security and detect suspicious student activity."
            ),
            "domain": "Education",
            "technologies": "Python, Machine Learning, Computer Vision"
        },
        "expected_project": "Online Exam Proctoring System",
        "expected_risk": "MODERATE"
    },
    {
        "id": 9,
        "name": "Automated News Verification",
        "query": {
            "title": "Automated News Verification System",
            "description": (
                "An artificial intelligence system that analyzes online news content "
                "and identifies potentially false or misleading information."
            ),
            "domain": "Media",
            "technologies": "Python, Machine Learning, Natural Language Processing"
        },
        "expected_project": "Fake News Detection",
        "expected_risk": "MODERATE"
    },
    {
        "id": 10,
        "name": "Recruitment Screening",
        "query": {
            "title": "Intelligent Recruitment Screening System",
            "description": (
                "An AI-powered recruitment system that analyzes candidate resumes "
                "and helps organizations identify suitable candidates based on job requirements."
            ),
            "domain": "Recruitment",
            "technologies": "Python, Machine Learning, Natural Language Processing"
        },
        "expected_project": "AI Resume Screening",
        "expected_risk": "HIGH"
    }
]
