
LEARNING_GUIDE = {

    "python": "Learn Python basics, functions and OOP.",

    "java": "Study Java programming and OOP concepts.",

    "git": "Learn Git commands and GitHub repositories.",

    "django": "Learn Django framework and web development.",

    "javascript": "Study JavaScript fundamentals and DOM.",

    "react": "Learn React components and state management.",

    "machine learning": "Study ML algorithms and model evaluation.",

    "tensorflow": "Learn TensorFlow and neural networks.",

    "pytorch": "Study PyTorch and deep learning.",

    "mysql": "Learn MySQL queries and database management.",

    "postgresql": "Study PostgreSQL and database operations.",

    "excel": "Learn Excel formulas and data analysis.",

    "power bi": "Learn Power BI dashboards and visualisation.",

    "spring": "Study Spring Boot and Java backend development."
}


def analyse_skill_gaps(missing_skills):

    results = []

    for skill in missing_skills:

        skill = skill.lower()

        suggestion = LEARNING_GUIDE.get(
            skill,
            "Explore beginner tutorials and practical projects for this skill."
        )

        results.append({
            "skill": skill,
            "suggestion": suggestion
        })

    return results
