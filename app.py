
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="SkillBridge AI",
    page_icon="🎯",
    layout="wide"
)

# Main heading
st.title("🎯 SkillBridge AI")

st.subheader("AI-Powered Job Match & Skill Gap Analyzer")

st.write(
    "Upload your resume and paste a job description "
    "to analyse your skills and job compatibility."
)

st.divider()

# Resume upload section
st.header("1. Upload Your Resume")

resume = st.file_uploader(
    "Choose your resume PDF",
    type=["pdf"]
)

# Job description section
st.header("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200,
    placeholder="Enter job requirements and skills..."
)

# Analysis button
if st.button("Analyse Resume", type="primary"):

    if resume is None:
        st.warning("Please upload your resume first.")

    elif not job_description.strip():
        st.warning("Please enter a job description.")

    else:
        st.success("Resume and job description received!")

st.divider()

st.caption("SkillBridge AI | Your Smart Career Assistant")
