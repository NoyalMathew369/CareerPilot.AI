import streamlit as st

st.set_page_config(
    page_title="CareerPilot AI",
    page_icon="🎓",
    layout="wide"
)

home = st.Page("app.py", title="Home", icon="🏠")
career = st.Page("pages/Career_Advisor.py", title="Career Advisor", icon="📊")
resume = st.Page("pages/Resume_Analyzer.py", title="Resume Analyzer", icon="📄")
interview = st.Page("pages/Interview_Coach.py", title="Interview Coach", icon="🎤")
roadmap = st.Page("pages/Learning_Roadmap.py", title="Learning Roadmap", icon="🗺️")
about = st.Page("pages/About.py", title="About", icon="ℹ️")

pg = st.navigation(
    [home, career, resume, interview, roadmap, about]
)

if pg.title == "Home":
    st.title("CareerPilot AI")
    st.subheader("Your Personal AI Career Mentor")

    st.write("""
Welcome to CareerPilot AI.

Use the navigation menu on the left to explore the application.
""")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Modules", "5")

    with col2:
        st.metric("AI Model", "Gemini 2.5 Flash")

    with col3:
        st.metric("Version", "1.0")

    st.markdown("---")

    st.write("""
### Features

- Career Advisor
- Resume Analyzer
- Interview Coach
- Learning Roadmap
- About
""")
else:
    pg.run()