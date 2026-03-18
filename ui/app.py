import sys
import os

# Allow Python to access the src folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from src.resume_parser import extract_text_from_pdf
from src.preprocess import clean_text
from src.similarity import calculate_similarity

# -------------------------
# Page configuration
# -------------------------
st.set_page_config(
    page_title="ATS Resume Screening System",
    page_icon="📄",
    layout="centered",
    initial_sidebar_state="expanded"
)

# -------------------------
# Custom CSS for styling
# -------------------------
st.markdown("""
<style>
body {
    background-color: #f0f2f6;
    font-family: 'Segoe UI', sans-serif;
}
h1 {
    color: #2c3e50;
    text-align: center;
    font-size: 36px;
}
h3 {
    color: #34495e;
}
.stButton>button {
    background-color: #1abc9c;
    color: white;
    font-size:16px;
    border-radius:8px;
    padding: 10px 24px;
}
.stFileUploader>div>input {
    border: 2px solid #1abc9c;
    padding: 5px;
    border-radius: 5px;
}
.stTextArea>div>textarea {
    border: 2px solid #1abc9c;
    border-radius: 5px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# Header Section with Image
# -------------------------
st.image("https://images.unsplash.com/photo-1581090700227-0d8d0d4d1c0a?crop=entropy&cs=tinysrgb&fit=max&fm=jpg&q=80&w=1080", use_column_width=True)
st.title("ATS Resume Screening System")
st.markdown("<p style='text-align:center; color:#7f8c8d;'>Upload a resume and paste the job description to get the ATS score</p>", unsafe_allow_html=True)

st.markdown("---")

# -------------------------
# Input Section
# -------------------------
st.subheader("Step 1: Provide Inputs")
col1, col2 = st.columns(2)

with col1:
    resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"], help="Select a PDF resume to analyze")

with col2:
    job_description = st.text_area("Paste Job Description", height=200, help="Paste the job description here")

st.markdown("---")

# -------------------------
# Action Button
# -------------------------
if st.button("Check ATS Score"):

    if resume_file is not None and job_description.strip() != "":
        with st.spinner("Processing resume..."):
            # Extract text from resume
            resume_text = extract_text_from_pdf(resume_file)

            # Clean text
            resume_clean = clean_text(resume_text)
            jd_clean = clean_text(job_description)

            # Calculate similarity score
            score = calculate_similarity(resume_clean, jd_clean)

        # Display score with color
        if score > 70:
            st.success(f"✅ ATS Score: {round(score, 2)}% - Resume Selected")
        elif score > 50:
            st.warning(f"⚠️ ATS Score: {round(score, 2)}% - Partial Match")
        else:
            st.error(f"❌ ATS Score: {round(score, 2)}% - Resume Rejected")

    else:
        st.warning("⚠️ Please upload a resume and enter job description")

st.markdown("---")

# -------------------------
# Footer
# -------------------------
st.markdown("<p style='text-align:center; color:#95a5a6;'>Developed by Shahin Sayyad | ATS Resume Screening System</p>", unsafe_allow_html=True)