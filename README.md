AI-Powered Resume Screener 
Overview

This project is an AI-powered resume screener built using Python, Streamlit, and NLP techniques.
It allows users to upload multiple resumes (PDF/DOCX) and a job description to extract skills, calculate match scores, and identify missing skills, providing a visual and interactive analysis.

Features

Upload one or more resumes in PDF or DOCX format

Paste job description to compare skills

Extract skills from resumes and job description using a predefined skills list

Calculate match score (%) using TF-IDF and cosine similarity

Display skills found, missing skills, and match percentage in a table

Bar chart visualization for matched vs missing skills (per resume)

Option to download results as CSV

Responsive and user-friendly Streamlit UI

Technologies Used

Python – Backend processing

Streamlit – Interactive web interface

PyPDF2 / docx2txt – Resume text extraction

scikit-learn – TF-IDF vectorization and cosine similarity

Pandas – Data manipulation and table display

Matplotlib – Visualization of skill matches
