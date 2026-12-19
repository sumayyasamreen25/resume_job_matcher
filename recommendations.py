
JOB_ROLES = {

    "Python Developer": [
        "python", "sql", "git", "django"
    ],

    "Java Developer": [
        "java", "sql", "spring", "git"
    ],

    "Web Developer": [
        "html", "css", "javascript", "react"
    ],

    "Data Analyst": [
        "python", "sql", "excel", "power bi"
    ],

    "Machine Learning Engineer": [
        "python", "machine learning",
        "tensorflow", "pytorch"
    ],

    "Database Developer": [
        "sql", "mysql", "postgresql"
    ]
}


def recommend_jobs(resume_skills):

    resume_skills = set(
        skill.lower() for skill in resume_skills
    )

    recommendations = []

    for role, required_skills in JOB_ROLES.items():

        matched = resume_skills.intersection(
            required_skills
        )

        score = (
            len(matched) / len(required_skills)
        ) * 100

        missing = set(required_skills) - resume_skills

        recommendations.append({
            "role": role,
            "score": round(score, 2),
            "matched_skills": sorted(matched),
            "missing_skills": sorted(missing)
        })

    recommendations.sort(
        key=lambda x: x["score"],
        reverse=True
    )

    return recommendations
