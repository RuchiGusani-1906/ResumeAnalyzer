# AI Technical Assessment & Resume Analyser

A professional, high-performance web application designed to evaluate candidate resumes, predict matching job fields using a trained machine learning pipeline, dynamically test candidates with structured technical quiz questions, and present details-rich performance scorecards with personalized upskilling guides.

---

## 🚀 Key Features

* **Resume Classification**: Leverages a trained Support Vector Machine (LinearSVC) model and TF-IDF vectorizer to categorize resumes across 10 specialized fields (e.g., Python Developer, Data Scientist, UI/UX Designer).
* **Skillset Gap Analysis**: Automatically scans and maps core keywords from parsed PDF files, highlighting missing skillsets and density distributions.
* **Interactive Assessment Engine**: Generates a dynamic, distraction-free technical assessment tailored to the predicted job role.
* **Two-Column Interactive Scorecard**: Displays calculated overall ratings (50% ATS match + 50% technical quiz), complete with detailed expandable QA lists and correct-answer feedback.
* **Upskilling Learning Hub**: Offers direct link recommendations for curated online resource paths mapped to specific technical tracks.
* **Responsive Visuals**: A beautiful, custom slate/blue/cyan glassmorphic interface optimized for desktop, tablet, and mobile devices.

---

## 🛠️ Technology Stack

* **Backend**: Python, Flask (Session-tracked, secure parsing boundaries)
* **Machine Learning**: Scikit-Learn (TF-IDF Vectorization, LinearSVC), Pandas, Joblib
* **PDF Parser**: PyPDF2
* **Frontend**: HTML5, Vanilla CSS, FontAwesome Icons

---

## 📦 Installation & Local Setup

### 1. Prerequisites
Make sure Python 3.8+ is installed on your system.

### 2. Clone the Repository
```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd ResumeAnalyzer
```

### 3. Create a Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Train the Classification Model
The classifier and vectorizer models must be trained before launching the application. Ensure you have the `UpdatedResumeDataSet.csv` in the root folder, then run:
```bash
python train_model.py
```
This generates the model files `resume_classifier.pkl` and `tfidf_vectorizer.pkl`.

---

## 💻 Running the Application

Set up your secure environment session keys and run the Flask server:

### Windows (PowerShell)
```powershell
$env:FLASK_SECRET_KEY="your-custom-production-secret-key"
python app.py
```

### macOS / Linux
```bash
export FLASK_SECRET_KEY="your-custom-production-secret-key"
python app.py
```

Open your browser and navigate to `http://127.0.0.1:5000/`.

---

## 📸 Screenshots

*(Add your application screenshots here once deployed)*

### Home Page
![Home Page Placeholder](static/images/screenshot_home.png)

### Assessment & Scorecard
![Scorecard Placeholder](static/images/screenshot_scorecard.png)

---

## 📄 License

This project is licensed under the MIT License. Feel free to use and modify it for your personal or commercial applications.
