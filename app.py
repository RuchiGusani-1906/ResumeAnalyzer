from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.utils import secure_filename
import joblib
import os
import re
import random
from PyPDF2 import PdfReader
from questions_data import QUESTIONS_POOL, COURSES

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "ai_interview_analyser_secret_key_12345")

# Setup Paths relative to this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

# Load ML Model
model_path = os.path.join(BASE_DIR, "resume_classifier.pkl")
tfidf_path = os.path.join(BASE_DIR, "tfidf_vectorizer.pkl")
model = joblib.load(model_path)
tfidf = joblib.load(tfidf_path)

# Skills mapping by Job Field
SKILLS_POOL = {
    "Python Developer": ["Python", "Django", "Flask", "FastAPI", "Git", "SQL", "PostgreSQL", "Docker", "AWS", "REST API", "Pytest", "Pandas", "NumPy"],
    "Data Scientist": ["Python", "Machine Learning", "Deep Learning", "Pandas", "NumPy", "Scikit-Learn", "SQL", "Tableau", "Statistics", "TensorFlow", "Keras", "PyTorch"],
    "Data Analyst": ["Excel", "SQL", "Tableau", "Power BI", "Python", "Pandas", "R", "Statistics", "Data Visualization", "Data Cleaning"],
    "Web Developer": ["HTML", "CSS", "JavaScript", "React", "Angular", "Vue", "Node.js", "Express", "MongoDB", "SQL", "Git", "Bootstrap", "Tailwind CSS"],
    "App Developer": ["Java", "Kotlin", "Swift", "Flutter", "React Native", "Dart", "Android Studio", "Xcode", "Firebase", "Git"],
    "AI/ML Developer": ["Python", "Machine Learning", "Deep Learning", "TensorFlow", "PyTorch", "Scikit-Learn", "NLP", "Computer Vision", "NumPy", "Pandas", "SQL"],
    "Cybersecurity Specialist": ["Networking", "Linux", "Cryptography", "Penetration Testing", "Firewalls", "Wireshark", "SIEM", "OWASP", "Vulnerability Assessment", "Security Audits"],
    "DevOps Engineer": ["CI/CD", "Docker", "Kubernetes", "Terraform", "Linux", "Git", "Jenkins", "AWS", "Bash", "Ansible"],
    "Cloud Architect": ["AWS", "Azure", "GCP", "Cloud Security", "Infrastructure as Code", "Serverless", "Docker", "Networking", "Architecture"],
    "UI/UX Designer": ["Figma", "Wireframing", "Prototyping", "Adobe XD", "User Research", "UI Design", "CSS", "Design Systems", "Typography"]
}

DEMO_RESUMES = {
    "Python Developer": """
        John Doe - Python Developer
        Email: john.doe@email.com
        Phone: +1 555 0199
        
        Education:
        Bachelor of Science in Computer Science - University of Tech (2020)
        
        Skills:
        Python, Django, Flask, FastAPI, Git, SQL, PostgreSQL, Docker, AWS, REST API, Pytest, Pandas, NumPy
        
        Experience:
        Software Engineer at DevCorp (2020 - Present)
        - Designed and implemented REST APIs using Python and Django.
        - Configured PostgreSQL databases and managed Docker containers.
        - Wrote automated tests using Pytest and managed version control with Git.
        
        Projects:
        E-Commerce Backend: Built a scalable backend API using FastAPI and PostgreSQL, containerized with Docker.
    """,
    "Data Scientist": """
        Jane Smith - Data Scientist
        Email: jane.smith@email.com
        Phone: +1 555 0244
        
        Education:
        Master of Science in Statistics - State University (2021)
        
        Skills:
        Python, Machine Learning, Deep Learning, Pandas, NumPy, Scikit-Learn, SQL, Tableau, Statistics, TensorFlow, PyTorch
        
        Experience:
        Data Scientist at DataLabs (2021 - Present)
        - Developed predictive models using Scikit-Learn and TensorFlow.
        - Performed statistical data analysis and designed interactive Tableau dashboards.
        - Structured ETL pipelines and queries using SQL databases.
        
        Projects:
        Customer Churn Predictor: Created a deep learning classification model using PyTorch achieving 92% accuracy.
    """,
    "Data Analyst": """
        Robert Johnson - Data Analyst
        Email: robert.j@email.com
        Phone: +1 555 0355
        
        Education:
        Bachelor of Business Administration - City College (2019)
        
        Skills:
        Excel, SQL, Tableau, Power BI, Python, Pandas, Statistics, Data Visualization, Data Cleaning
        
        Experience:
        Data Analyst at Business Solutions (2019 - Present)
        - Maintained financial reports in Excel and designed SQL queries for operations.
        - Built Power BI and Tableau dashboards for senior leadership.
        - Performed data cleaning and visualization tasks on regional sales datasets using Python and Pandas.
        
        Projects:
        Market Analysis Dashboard: Cleaned and structured 5 years of historical company sales data using Pandas.
    """,
    "Web Developer": """
        Emily Davis - Web Developer
        Email: emily.d@email.com
        
        Education:
        Degree in Information Technology - Technical Institute (2020)
        
        Skills:
        HTML, CSS, JavaScript, React, Node.js, Express, MongoDB, SQL, Git, Bootstrap, Tailwind CSS
        
        Experience:
        Web Developer at WebStudio (2020 - Present)
        - Built responsive user interfaces using React and Tailwind CSS.
        - Implemented RESTful APIs using Node.js and Express with MongoDB databases.
        - Managed codebases using Git version control and styled responsive components.
        
        Projects:
        Task Manager App: A full-stack MERN application incorporating authentication and Tailwind styling.
    """,
    "App Developer": """
        Michael Wilson - Mobile App Developer
        Email: michael.w@email.com
        
        Education:
        BS in Software Engineering - National University (2021)
        
        Skills:
        Java, Kotlin, Swift, Flutter, React Native, Dart, Android Studio, Xcode, Firebase, Git
        
        Experience:
        Mobile Developer at Appworks (2021 - Present)
        - Engineered native Android applications using Kotlin and Android Studio.
        - Built cross-platform mobile apps using Flutter and Dart.
        - Integrated Firebase push notifications, analytics, and authentication.
        
        Projects:
        Social Connect App: Developed a hybrid application using React Native and Firebase database.
    """,
    "AI/ML Developer": """
        David Miller - AI/ML Engineer
        Email: david.m@email.com
        
        Education:
        Master in Artificial Intelligence - Advanced Tech University (2021)
        
        Skills:
        Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, Scikit-Learn, NLP, Computer Vision, NumPy, Pandas, SQL
        
        Experience:
        ML Research Engineer at IntellectAI (2021 - Present)
        - Designed Natural Language Processing (NLP) models using Transformers.
        - Implemented computer vision pipelines using OpenCV and PyTorch.
        - Formulated classification algorithms using Scikit-Learn and NumPy.
        
        Projects:
        Smart Image Classifier: Built a PyTorch CNN model containerized for image categorization.
    """,
    "Cybersecurity Specialist": """
        Sarah Taylor - Cybersecurity Specialist
        Email: sarah.t@email.com
        
        Education:
        B.Sc. in Cybersecurity - Security College (2019)
        
        Skills:
        Networking, Linux, Cryptography, Penetration Testing, Firewalls, Wireshark, SIEM, OWASP, Vulnerability Assessment
        
        Experience:
        Security Operations Analyst at SecureNet (2019 - Present)
        - Monitored network security threats and configured firewalls.
        - Conducted vulnerability assessments and security audits using Wireshark and SIEM tools.
        - Recommended remediation strategies based on OWASP security guidelines.
        
        Projects:
        Network Security Audit: Led penetration testing and network mapping across 50 server endpoints in Linux environments.
    """,
    "DevOps Engineer": """
        Alex Rivera - DevOps Engineer
        Email: alex.rivera@email.com
        Phone: +1 555 0811
        
        Education:
        Bachelor of Science in Software Engineering - Tech University (2020)
        
        Skills:
        CI/CD, Docker, Kubernetes, Terraform, Linux, Git, Jenkins, AWS, Bash, Ansible
        
        Experience:
        DevOps Engineer at CloudScale (2020 - Present)
        - Engineered CI/CD pipelines using Jenkins and Git hooks.
        - Managed container orchestrations using Kubernetes cluster pods.
        - Deployed scalable infrastructure via Terraform code templates.
        
        Projects:
        Automated Deploy Engine: Built an Ansible configuration manager to deploy containerized code to AWS EC2 instances.
    """,
    "Cloud Architect": """
        Marcus Vance - Cloud Solutions Architect
        Email: marcus.v@email.com
        
        Education:
        M.Sc. in Distributed Systems - State University (2018)
        
        Skills:
        AWS, Azure, GCP, Cloud Security, Infrastructure as Code, Serverless, Docker, Networking, Architecture
        
        Experience:
        Cloud Architect at EnterpriseCloud (2018 - Present)
        - Designed high-availability AWS VPC networking schemas.
        - Formulated Serverless microservice architectures using Azure Functions and AWS Lambda.
        - Enforced Cloud Security policies using IAM roles and centralized routing.
        
        Projects:
        Multi-Region Failover: Configured Terraform infrastructure plans creating active-active subnets globally.
    """,
    "UI/UX Designer": """
        Sophia Chen - UI/UX Designer
        Email: sophia.c@email.com
        
        Education:
        Bachelor of Fine Arts in Interaction Design - Art Academy (2021)
        
        Skills:
        Figma, Wireframing, Prototyping, Adobe XD, User Research, UI Design, CSS, Design Systems, Typography
        
        Experience:
        UI/UX Designer at CreativeMinds (2021 - Present)
        - Designed web and mobile user interfaces using Figma and Adobe XD.
        - Conducted user research interviews and developed user journey wireframes.
        - Maintained cohesive design systems and structured typography rules.
        
        Projects:
        Fintech App Redesign: Restructured a credit portal mobile interface resulting in 30% conversion improvements.
    """
}




# Extract Text From PDF
def extract_text(pdf_path):
    text = ""
    # Try PyPDF2 first
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
    except Exception as e:
        print("PyPDF2 Error:", e)

    # Try pdfplumber if text is empty or too short
    if len(text.strip()) < 50:
        try:
            import pdfplumber
            with pdfplumber.open(pdf_path) as pdf:
                text_list = []
                for page in pdf.pages:
                    p_text = page.extract_text()
                    if p_text:
                        text_list.append(p_text)
                text = "\n".join(text_list)
        except Exception as e:
            print("pdfplumber Error:", e)
            
    return text


# Home Page
@app.route("/")
def home():
    # Clear session to start clean
    session.clear()
    return render_template("index.html")


# Analyze Resume & Predict Category
@app.route("/analyze", methods=["POST"])
def analyze():
    if "job_role" not in request.form:
        return redirect(url_for("home"))

    job_role = request.form["job_role"]
    use_demo = request.form.get("use_demo") == "true"
    scanned_pdf_warning = False

    if use_demo:
        resume_text = DEMO_RESUMES.get(job_role, "")
    else:
        if "resume" not in request.files:
            return redirect(url_for("home"))

        file = request.files["resume"]

        if file.filename == "":
            return "Please select a resume", 400

        if not file.filename.lower().endswith(".pdf"):
            return "Only PDF files are allowed", 400

        # Save PDF securely
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(filepath)

        # Extract text
        resume_text = extract_text(filepath)

        # Delete file after text extraction to fulfill privacy guarantee
        try:
            if os.path.exists(filepath):
                os.remove(filepath)
        except Exception as e:
            print("Error deleting uploaded file:", e)
        if len(resume_text.strip()) < 30:
            scanned_pdf_warning = True
            resume_text = "Scanned PDF Document - Image Only"

    # TF-IDF Vectorizer & Classification
    vector = tfidf.transform([resume_text])
    prediction = model.predict(vector)
    if scanned_pdf_warning:
        predicted_category = job_role
    else:
        predicted_category = str(prediction[0])

    # Core Skill Matching
    resume_text_lower = resume_text.lower()
    expected_skills = SKILLS_POOL.get(job_role, [])
    found_skills = []
    missing_skills = []

    for skill in expected_skills:
        if skill.lower() in resume_text_lower:
            found_skills.append(skill)
        else:
            missing_skills.append(skill)

    # Resume strengths & improvements checks
    good_points = []
    bad_points = []
    sections_found = 0

    sections_checked = {
        "Education": ["education", "degree", "university", "college", "school"],
        "Experience": ["experience", "work", "history", "employment", "job"],
        "Projects": ["project", "portfolio", "key projects"],
        "Skills": ["skills", "expertise", "competencies", "technologies"]
    }

    for section_name, keywords in sections_checked.items():
        found = False
        for kw in keywords:
            if kw in resume_text_lower:
                found = True
                break
        if found:
            sections_found += 1
            good_points.append(f"Includes a clear '{section_name}' section.")
        else:
            bad_points.append(f"Missing a dedicated '{section_name}' section header.")

    # Contact details regex
    email_match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', resume_text)
    phone_match = re.search(r'\+?\d[\d -]{8,12}\d', resume_text)
    if email_match or phone_match:
        good_points.append("Contact details (Email/Phone) are present.")
        sections_found += 1
    else:
        bad_points.append("No contact details (Email or Phone number) detected.")

    # Word count check
    word_count = len(resume_text.split())
    if 250 <= word_count <= 850:
        good_points.append(f"Ideal resume length ({word_count} words).")
    elif word_count < 250:
        bad_points.append(f"Resume is very brief ({word_count} words). Add details about your experience.")
    else:
        bad_points.append(f"Resume is long ({word_count} words). Try to fit it into 1-2 pages.")

    # ATS score calculation
    base_score = 40
    section_score = (sections_found / 5) * 40
    
    total_expected = len(expected_skills)
    matched_count = len(found_skills)
    skill_score = 0
    if total_expected > 0:
        skill_score = (matched_count / total_expected) * 20

    ats_score = int(base_score + section_score + skill_score)
    ats_score = min(100, max(0, ats_score))

    if matched_count >= 5:
        good_points.append(f"Strong density of relevant skills ({matched_count} matches).")
    else:
        bad_points.append(f"Low density of core skills for this role. Add keywords like: {', '.join(missing_skills[:4])}.")

    if scanned_pdf_warning:
        bad_points.insert(0, "The PDF file is unreadable (likely a scanned image). Text extraction failed.")

    # Difficulty determination
    if ats_score < 50:
        difficulty = "easy"
        ats_status = "Low Match"
    elif ats_score < 75:
        difficulty = "medium"
        ats_status = "Good Match"
    else:
        difficulty = "hard"
        ats_status = "Excellent Match"

    # Select 5 random questions for this role and difficulty
    questions_list = QUESTIONS_POOL.get(job_role, {}).get(difficulty, [])
    # In case there are not enough questions, fall back or pick all
    num_pick = min(5, len(questions_list))
    
    # Shuffle options of each selected question dynamically to avoid Option A bias
    selected_questions = []
    for q in random.sample(questions_list, num_pick):
        q_copy = {
            "id": q["id"],
            "question": q["question"],
            "options": list(q["options"]),
            "answer": q["answer"],
            "explanation": q["explanation"]
        }
        random.shuffle(q_copy["options"])
        selected_questions.append(q_copy)

    # Save to session
    session["job_role"] = job_role
    session["ats_score"] = ats_score
    session["ats_status"] = ats_status
    session["category"] = predicted_category
    session["found_skills"] = found_skills
    session["missing_skills"] = missing_skills
    session["good_points"] = good_points
    session["bad_points"] = bad_points
    session["difficulty"] = difficulty
    session["questions"] = selected_questions
    session["current_question_index"] = 0
    session["answers"] = {}
    session["scanned_pdf_warning"] = scanned_pdf_warning

    return redirect(url_for("analysis"))


# Analysis Page
@app.route("/analysis")
def analysis():
    if "job_role" not in session:
        return redirect(url_for("home"))
    return render_template(
        "analysis.html",
        job_role=session.get("job_role"),
        ats_score=session.get("ats_score"),
        ats_status=session.get("ats_status"),
        category=session.get("category"),
        good_points=session.get("good_points"),
        bad_points=session.get("bad_points"),
        found_skills=session.get("found_skills"),
        missing_skills=session.get("missing_skills"),
        difficulty=session.get("difficulty"),
        scanned_pdf_warning=session.get("scanned_pdf_warning", False)
    )


# Interview Page (MCQ Questions assessment)
@app.route("/interview")
def interview():
    if "questions" not in session:
        return redirect(url_for("home"))

    questions = session["questions"]
    index = session.get("current_question_index", 0)

    if index >= len(questions):
        return redirect(url_for("evaluate_interview"))

    current_q = questions[index]
    return render_template(
        "interview.html",
        question=current_q,
        q_num=index + 1,
        total_qs=len(questions),
        job_role=session.get("job_role")
    )


# Submit Answer endpoint
@app.route("/submit_answer", methods=["POST"])
def submit_answer():
    if "questions" not in session:
        return redirect(url_for("home"))

    questions = session["questions"]
    index = session.get("current_question_index", 0)
    current_q = questions[index]

    # Save answer selection
    selected_option = request.form.get("option", "")
    answers = session.get("answers", {})
    answers[current_q["id"]] = selected_option
    session["answers"] = answers

    # Advance to next question
    session["current_question_index"] = index + 1
    return redirect(url_for("interview"))


# Evaluate Quiz & Show Final Results
@app.route("/evaluate_interview")
def evaluate_interview():
    if "questions" not in session:
        return redirect(url_for("home"))

    questions = session["questions"]
    answers = session.get("answers", {})

    correct_count = 0
    detailed_results = []

    for q in questions:
        user_ans = answers.get(q["id"], "No Answer")
        is_correct = (user_ans == q["answer"])
        if is_correct:
            correct_count += 1
        detailed_results.append({
            "question": q["question"],
            "options": q["options"],
            "user_answer": user_ans,
            "correct_answer": q["answer"],
            "explanation": q["explanation"],
            "is_correct": is_correct
        })

    # Quiz Score %
    quiz_score = int((correct_count / len(questions)) * 100)
    overall_score = int((session.get("ats_score", 0) * 0.5) + (quiz_score * 0.5))

    if overall_score >= 80:
        verdict = "Ready for Hire"
        status_color = "success"
    elif overall_score >= 60:
        verdict = "Strong Potential (Need Practice)"
        status_color = "warning"
    else:
        verdict = "Practice & Learning Recommended"
        status_color = "danger"

    # Course recommendation check
    job_role = session.get("job_role")
    suggest_course = COURSES.get(job_role)

    return render_template(
        "quiz_result.html",
        job_role=job_role,
        ats_score=session.get("ats_score"),
        ats_status=session.get("ats_status"),
        good_points=session.get("good_points"),
        bad_points=session.get("bad_points"),
        quiz_score=quiz_score,
        correct_count=correct_count,
        total_questions=len(questions),
        detailed_results=detailed_results,
        overall_score=overall_score,
        verdict=verdict,
        status_color=status_color,
        suggest_course=suggest_course,
        all_courses=COURSES
    )


if __name__ == "__main__":
    app.run(debug=True)