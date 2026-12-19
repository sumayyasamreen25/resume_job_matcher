
from report_generator import generate_report

score = 75.5

matched_skills = [
    "Python",
    "Java",
    "SQL",
    "HTML"
]

missing_skills = [
    "Git",
    "React"
]

recommendations = [
    {
        "role": "Python Developer",
        "score": 50.0
    },
    {
        "role": "Web Developer",
        "score": 50.0
    },
    {
        "role": "Data Analyst",
        "score": 50.0
    }
]

learning_plan = [
    {
        "skill": "git",
        "suggestion": "Learn Git commands and GitHub repositories."
    },
    {
        "skill": "react",
        "suggestion": "Learn React components and state management."
    }
]

pdf_data = generate_report(
    score,
    matched_skills,
    missing_skills,
    recommendations,
    learning_plan
)

with open("Resume_Analysis_Report.pdf", "wb") as file:
    file.write(pdf_data)

print("PDF Report Generated Successfully!")
print("File: Resume_Analysis_Report.pdf")
