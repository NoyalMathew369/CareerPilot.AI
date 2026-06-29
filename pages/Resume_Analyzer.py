import streamlit as st
import os
import fitz
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def extract_text_from_pdf(uploaded_file):
    text = ""
    pdf = fitz.open(stream=uploaded_file.read(), filetype="pdf")

    for page in pdf:
        text += page.get_text()

    return text


st.title("Resume Analyzer")

st.write("Upload your resume to receive AI-powered analysis.")

uploaded_file = st.file_uploader(
    "Upload Resume (PDF)",
    type=["pdf"]
)

if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload a resume first.")

    else:

        resume_text = extract_text_from_pdf(uploaded_file)

        prompt = f"""
You are an expert ATS Resume Reviewer.

Analyze the following resume.

Resume:
{resume_text}

Generate a report with the following sections:

# ATS Score
Give a score out of 100.

# Resume Strengths

# Resume Weaknesses

# Missing Skills

# Formatting Suggestions

# Grammar Suggestions

# Recommended Certifications

# Recommended Projects

# Resume Summary

# Final Suggestions
"""

        with st.spinner("Analyzing Resume..."):

            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

        st.success("Resume Analysis Complete")

        st.markdown(response.text)
        st.download_button(
    "Download Report",
    response.text,
    file_name="Resume_Report.txt",
    mime="text/plain"
)