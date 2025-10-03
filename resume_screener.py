import streamlit as st
import PyPDF2
import docx2txt
import re
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt

# ---------------------------
# Helper functions
# ---------------------------
def extract_text_from_pdf(file):
    text = ""
    try:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() or ""
    except:
        st.error("Error reading PDF file.")
    return text

def extract_text_from_docx(file):
    try:
        text = docx2txt.process(file)
    except:
        st.error("Error reading DOCX file.")
        text = ""
    return text

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text

# Predefined skills list
skills_list = ["python", "java", "c++", "c", "sql", "mysql", "mongodb", "html", "css",
               "javascript", "react", "node", "django", "flask", "aws", "git",
               "machine learning", "deep learning", "data science", "nlp"]

def extract_skills(text):
    found = [skill for skill in skills_list if skill in text.lower()]
    return list(set(found))

def match_score(resume_text, job_text):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, job_text])
    similarity = cosine_similarity(vectors[0], vectors[1])
    return round(similarity[0][0] * 100, 2)

# ---------------------------
# Streamlit UI
# ---------------------------
st.set_page_config(page_title="AI-Powered Resume Screener", layout="wide")

st.title("📄 AI-Powered Resume Screener")
st.write("Upload resumes and a job description to get skill matches and fit score.")

job_description = st.text_area("Paste Job Description here:")

uploaded_files = st.file_uploader("Upload one or more resumes (PDF/DOCX)", type=["pdf", "docx"], accept_multiple_files=True)

results = []

if uploaded_files and job_description.strip():
    for uploaded_file in uploaded_files:
        # Extract text
        if uploaded_file.name.endswith(".pdf"):
            resume_text = extract_text_from_pdf(uploaded_file)
        else:
            resume_text = extract_text_from_docx(uploaded_file)

        resume_text_clean = clean_text(resume_text)
        job_text_clean = clean_text(job_description)

        # Skill extraction
        resume_skills = extract_skills(resume_text_clean)
        jd_skills = extract_skills(job_text_clean)

        # Matching score
        score = match_score(resume_text_clean, job_text_clean)

        # Missing skills
        missing_skills = [s for s in jd_skills if s not in resume_skills]

        results.append({
            "Resume": uploaded_file.name,
            "Match Score (%)": score,
            "Skills Found": ", ".join(resume_skills) if resume_skills else "None",
            "Missing Skills": ", ".join(missing_skills) if missing_skills else "None"
        })

    # Convert to DataFrame
    df = pd.DataFrame(results)
    st.subheader("📊 Results")
    st.dataframe(df)

    # Download CSV option
    csv = df.to_csv(index=False).encode('utf-8')
    st.download_button("Download Results as CSV", data=csv, file_name="resume_results.csv", mime="text/csv")

    # Bar chart of skill matches (first resume only for simplicity)
    st.subheader("🔍 Skill Match Visualization (First Resume)")
    first_resume = results[0]
    matched = len(first_resume["Skills Found"].split(", ")) if first_resume["Skills Found"] != "None" else 0
    missing = len(first_resume["Missing Skills"].split(", ")) if first_resume["Missing Skills"] != "None" else 0

    fig, ax = plt.subplots()
    ax.bar(["Matched Skills", "Missing Skills"], [matched, missing], color=["green", "red"])
    ax.set_ylabel("Count")
    st.pyplot(fig)