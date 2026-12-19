
import re

SKILLS_DATABASE = {
    "Programming Languages": [
        "python", "java", "c", "c++", "javascript"
    ],

    "Web Development": [
        "html", "css", "react", "node.js", "bootstrap"
    ],

    "Database": [
        "sql", "mysql", "mongodb", "postgresql"
    ],

    "AI and Machine Learning": [
        "machine learning",
        "deep learning",
        "artificial intelligence",
        "nlp",
        "data science",
        "tensorflow",
        "pytorch"
    ],

    "Tools": [
        "git", "github", "vs code",
        "docker", "excel", "power bi"
    ],

    "Soft Skills": [
        "communication",
        "teamwork",
        "leadership",
        "problem solving",
        "time management"
    ]
}


def extract_skills(resume_text):

    found_skills = {}

    text = resume_text.lower()

    for category, skills in SKILLS_DATABASE.items():

        matched = []

        for skill in skills:

            pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"

            if re.search(pattern, text):
                matched.append(skill)

        if matched:
            found_skills[category] = matched

    return found_skills


def get_all_skills(found_skills):

    all_skills = []

    for category, skills in found_skills.items():

        all_skills.extend(skills)

    return all_skills
