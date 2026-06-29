# CareerPilot AI

CareerPilot AI is an AI-powered career guidance platform built using Streamlit and Google's Gemini API. It helps students explore career paths, analyze resumes, prepare for interviews, and create personalized learning roadmaps.

## Features

- Career Advisor
  - Personalized career recommendations
  - Skill gap analysis
  - Career readiness guidance

- Resume Analyzer
  - Resume text extraction from PDF
  - ATS-style resume analysis
  - Strengths and weaknesses
  - Missing skills
  - Resume improvement suggestions

- Interview Coach
  - Technical interview questions
  - HR interview questions
  - Scenario-based questions
  - Sample answers

- Learning Roadmap
  - Personalized weekly learning plan
  - Recommended certifications
  - Beginner project suggestions

## Tech Stack

- Python
- Streamlit
- Google Gemini API
- PyMuPDF
- Python Dotenv

## Project Structure

```
CareerPilot-AI/
│
├── app.py
├── prompts.py
├── utils.py
├── requirements.txt
├── .gitignore
├── README.md
├── assets/
└── pages/
    ├── Career_Advisor.py
    ├── Resume_Analyzer.py
    ├── Interview_Coach.py
    ├── Learning_Roadmap.py
    └── About.py
```

## Installation

### Clone the repository

```bash
git clone https://github.com/your-username/CareerPilot-AI.git
```

### Go to the project folder

```bash
cd CareerPilot-AI
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Create a `.env` file

```text
GEMINI_API_KEY=YOUR_API_KEY
```

### Run the application

```bash
streamlit run app.py
```

## Screenshots

Add screenshots of:

- Home Page
- Career Advisor
- Resume Analyzer
- Interview Coach
- Learning Roadmap

## Future Improvements

- Resume score dashboard
- PDF report download
- Job recommendations
- Career progress tracking
- AI career chat assistant

## Developer

**Noyal Mathew Thomas**

B.Tech Computer Science Engineering

CareerPilot AI was developed as a project for the Kaggle AI Agents Capstone.

## License

This project is created for educational purposes.