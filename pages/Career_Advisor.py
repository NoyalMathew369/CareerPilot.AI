import streamlit as st
import os
from dotenv import load_dotenv
from google import genai
from prompts import career_prompt

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

st.title("Career Advisor")

st.write("Enter your details to receive personalized career guidance.")

with st.form("career_form"):

    name = st.text_input("Name")

    education = st.text_input("Education")

    skills = st.text_input("Skills")

    interests = st.text_input("Interests")

    goal = st.text_input("Career Goal")

    submitted = st.form_submit_button("Generate Career Report")

if submitted:

    prompt = career_prompt.format(
        name=name,
        education=education,
        skills=skills,
        interests=interests,
        goal=goal,
        resume="No resume uploaded."
    )

    with st.spinner("Generating career report..."):

        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

    st.success("Career Report Generated")

    st.markdown(response.text)