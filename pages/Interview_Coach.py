import streamlit as st
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

st.title("Interview Coach")

st.write("Prepare for your interviews with AI-generated questions and answers.")

job_role = st.text_input("Job Role")
experience = st.selectbox(
    "Experience Level",
    ["Fresher", "0-1 Years", "1-3 Years", "3+ Years"]
)

difficulty = st.selectbox(
    "Difficulty",
    ["Easy", "Medium", "Hard"]
)

if st.button("Generate Interview Questions"):

    prompt = f"""
You are an experienced technical interviewer.

Generate interview questions for a candidate applying for:

Job Role: {job_role}
Experience: {experience}
Difficulty: {difficulty}

Generate:

## Technical Questions
Provide 5 technical questions with short ideal answers.

## HR Questions
Provide 3 HR questions with sample answers.

## Scenario-Based Questions
Provide 2 scenario-based questions with ideal answers.

## Interview Tips
Give practical tips to perform well in the interview.

## Common Mistakes
List mistakes candidates should avoid.
"""

    with st.spinner("Preparing interview questions..."):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

    st.success("Interview Questions Generated")

    st.markdown(response.text)