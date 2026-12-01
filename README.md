# 🚀 AI-Driven Project Discovery, Similarity Analysis & Innovation Support Platform

<p align="center">
  <strong>Discover. Analyze. Innovate.</strong>
</p>

<p align="center">
  An AI-powered platform that helps students discover existing projects, analyze similarities, identify innovation opportunities, and develop differentiated project ideas.
</p>

---

## 📌 About the Project

**Project Discovery AI** is an intelligent web-based platform designed to help students, researchers, and innovators explore existing projects and develop meaningful new ideas.

Traditional project repositories allow users to browse existing projects but provide limited assistance in understanding how similar a new idea is to previously developed projects.

Project Discovery AI addresses this challenge by integrating Artificial Intelligence, semantic search, similarity analysis, explainable results, and innovation gap identification into a unified platform.

The system uses **Sentence-BERT (SBERT), FAISS, Cosine Similarity, and Hybrid Similarity Analysis** to compare submitted project ideas against an existing project repository.

Beyond similarity detection, the platform provides personalized student dashboards, analysis history, mentor connections, industry information, and public problem discovery.

---

## 🎯 Project Objectives

- Help students discover existing projects related to their ideas.
- Identify similarities between proposed and existing projects.
- Provide understandable explanations of similarity results.
- Identify potential innovation gaps.
- Recommend improvements and alternative technologies.
- Encourage original thinking and problem-oriented innovation.
- Connect students with mentors and industry-related opportunities.

---

## ✨ Key Features

### 1. 🤖 AI-Powered Project Similarity Detection
- Analyzes project titles and descriptions.
- Uses Sentence-BERT embeddings for semantic understanding.
- Uses FAISS for efficient similarity search.
- Applies cosine similarity to compare project representations.
- Combines multiple similarity dimensions using a hybrid scoring approach.

### 2. 📊 Hybrid Similarity Analysis

The platform evaluates project similarity using four dimensions:

| Similarity Dimension | Weight |
|---|---:|
| Semantic Similarity | 50% |
| Title Similarity | 15% |
| Domain Similarity | 15% |
| Technology Similarity | 20% |

The weighted scores are combined to generate an overall similarity score.

### 3. 🚦 Similarity Risk Classification

Projects are categorized according to their calculated similarity scores:

| Risk Level | Similarity Score |
|---|---|
| High | ≥ 0.75 |
| Moderate | ≥ 0.50 and < 0.75 |
| Low | < 0.50 |

These classifications provide an initial indication of similarity and are not definitive proof of plagiarism or originality.

### 4. 🔍 Explainable AI Analysis
- Provides similarity breakdowns.
- Highlights common project features.
- Identifies differences between related projects.
- Helps students understand why projects were considered similar.

### 5. 💡 Innovation Gap Analysis
- Identifies potential areas for project improvement.
- Highlights opportunities to differentiate project ideas.
- Encourages students to explore additional functionalities and approaches.

### 6. 🧠 AI-Based Recommendations
- Suggests possible project improvements.
- Recommends alternative approaches.
- Encourages exploration of additional technologies and features.

### 7. 📚 Project Repository
- Centralized collection of existing projects.
- Explore projects by domain and technology.
- View project descriptions and details.
- Submit new project entries.

### 8. 👨‍🎓 Student Authentication
- Student registration and login.
- Secure password hashing.
- Session-based authentication.
- Logout functionality.
- Protected student-specific pages.

### 9. 📈 Personalized Student Dashboard
- Displays individual analysis statistics.
- Shows high, moderate, and low similarity counts.
- Provides access to recent analysis activities.
- Offers quick navigation to platform features.

### 10. 🕒 Personal Analysis History
- Stores previous similarity analyses.
- Associates analysis records with individual student accounts.
- Allows students to revisit previous results.
- Maintains privacy between student accounts.

### 11. 👨‍🏫 Mentor Module
- Browse available mentors.
- Explore mentor information.
- Submit mentorship requests.

### 12. 🏭 Industry and Problem Discovery
- Explore industry-related information.
- Discover public problem statements.
- Encourage practical, real-world project development.

### 13. 📝 Complaint and Feedback Module
- Provides a facility for students to submit complaints and feedback.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Flask |
| AI Model | Sentence-BERT (SBERT) |
| Semantic Search | FAISS |
| Similarity Calculation | Cosine Similarity |
| Frontend | HTML, CSS, JavaScript |
| Database | SQLite |
| Authentication | Flask Sessions, Werkzeug Password Hashing |
| Version Control | Git, GitHub |

---

## 🧠 AI Methodology

The platform follows a hybrid similarity analysis pipeline.

```text
          Student Project Submission
                     |
                     v
             Input Processing
                     |
                     v
          Sentence-BERT Embeddings
                     |
                     v
              FAISS Search
                     |
                     v
          Similarity Calculations
                     |
          +----------+----------+
          |          |          |
          v          v          v
       Semantic    Title     Domain &
      Similarity Similarity Technology
          |          |          |
          +----------+----------+
                     |
                     v
           Hybrid Similarity Score
                     |
                     v
           Risk Classification
                     |
                     v
          Explainable AI Analysis
                     |
                     v
            Innovation Gap
                     |
                     v
          Intelligent Recommendations
```

### Hybrid Similarity Formula

The overall similarity score is calculated using:

**Overall Score =**

- (Semantic Similarity × 0.50)
- + (Title Similarity × 0.15)
- + (Domain Similarity × 0.15)
- + (Technology Similarity × 0.20)

The resulting score is used for similarity classification and further analysis.

---

## 📂 Project Structure

```text
AI-Project-Discovery/
│
├── ai/
│   ├── config.py
│   ├── embeddings.py
│   ├── explainability.py
│   ├── faiss_search.py
│   ├── hybrid_similarity.py
│   ├── innovation_gap.py
│   ├── recommendations.py
│   ├── risk_classifier.py
│   └── similarity_engine.py
│
├── data/
│   └── projects.csv
│
├── database/
│   ├── db.py
│   ├── models.py
│   ├── student_models.py
│   ├── mentor_models.py
│   ├── complaint_models.py
│   └── industry_models.py
│
├── evaluation/
│   ├── evaluation_dataset.py
│   ├── evaluator.py
│   └── metrics.py
│
├── routes/
│   ├── auth.py
│   ├── api.py
│   └── views.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
├── templates/
│   ├── dashboard.html
│   ├── similarity.html
│   ├── results.html
│   ├── history.html
│   ├── repository.html
│   ├── login.html
│   ├── register.html
│   └── ...
│
├── tests/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later.
- Git.
- A code editor such as Visual Studio Code.

### 1. Clone the Repository

```bash
git clone https://github.com/Birundha02/AI-Project-Discovery.git
```

### 2. Navigate to the Project Directory

```bash
cd AI-Project-Discovery
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```powershell
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

Ensure that `requirements.txt` contains all required project dependencies before running this command.

### 6. Run the Application

```bash
python app.py
```

### 7. Open the Application

Visit:

```text
http://127.0.0.1:5000/
```

---

## 🔐 Security and Privacy

- Passwords are stored using secure password hashing rather than plain text.
- Session-based authentication protects student-specific pages.
- Analysis history is associated with individual student accounts.
- Student records are separated to prevent unauthorized access to personal analysis history.
- Environment-specific secrets should be configured through environment variables.

---

## 🧪 Testing and Evaluation

The project includes test modules for:

- AI similarity components.
- AI processing pipeline.
- Evaluation metrics.
- Platform functionality.
- Student platform functionality.

The evaluation module supports testing the similarity engine against a controlled dataset.

---

## 🚀 Future Enhancements

The platform can be extended with:

- Midnight Intelligence – Soft Edition UI redesign.
- Saved projects and bookmarking.
- Advanced project filtering and discovery.
- Improved innovation recommendations.
- Mentor-student interaction enhancements.
- PostgreSQL database migration.
- Cloud deployment.
- Expanded evaluation using larger and more diverse datasets.

---

## ⚠️ Important Note

Similarity scores are analytical indicators based on the implemented similarity methodology. They should not be treated as definitive plagiarism detection results or guarantees of project originality. The effectiveness of the system depends on the quality and coverage of the project repository.

---

## 👩‍💻 Developer

**Birundha Elavazhagan**

B.Tech – Information Technology

Panimalar Engineering College

GitHub: [@Birundha02](https://github.com/Birundha02)

---

## ⭐ Support

If you find this project interesting, consider giving the repository a star!

Your feedback and suggestions are welcome.

**Project Discovery AI – Discover Existing Work. Identify Opportunities. Innovate Better.**
