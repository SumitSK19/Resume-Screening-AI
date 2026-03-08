import streamlit as st
from utils import (
    extract_text_from_pdf,
    clean_text,
    extract_skills,
    calculate_similarity
)

st.set_page_config(page_title="Resume Screening AI", layout="wide")

st.title(" Resume Screening AI Tool")
st.write("Upload your resume and check how well it matches the job description.")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

job_description = st.text_area("Paste Job Description Here")

if uploaded_file and job_description:

    resume_text = extract_text_from_pdf(uploaded_file)

    cleaned_resume = clean_text(resume_text)
    cleaned_jd = clean_text(job_description)

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(job_description)
    score = calculate_similarity(cleaned_resume, cleaned_jd)

    missing_skills = list(set(jd_skills) - set(resume_skills))

    st.subheader(" Match Score")
    st.progress(int(score))
    st.write(f"### {score}% Match")

    st.subheader(" Skills Found in Resume")
    st.write(resume_skills)

    st.subheader(" Missing Skills")
    st.write(missing_skills)