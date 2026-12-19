import re


def generate_resume_suggestions(
    resume_text,
    job_description,
    missing_skills
):
    resume = resume_text.lower()
    suggestions = []

    # Check professional summary
    if not any(word in resume for word in [
        "summary", "objective", "profile"
    ]):
        suggestions.append(
            "Add a professional summary describing your "
            "education, strengths and career interests."
        )

    # Check project details
    if "project" not in resume:
        suggestions.append(
            "Add academic or personal projects with their "
            "technologies and your contributions."
        )

    # Check measurable achievements
    if not re.search(r"\b\d+%|\b\d+\+?\b", resume):
        suggestions.append(
            "Include measurable achievements where possible, "
            "such as project results or performance improvements."
        )

    # Check action-oriented wording
    action_verbs = [
        "developed", "created", "designed",
        "implemented", "built", "managed",
        "improved", "analysed"
    ]

    if not any(word in resume for word in action_verbs):
        suggestions.append(
            "Use clear action verbs to describe your project "
            "work and responsibilities."
        )

    # Job-specific skill suggestions
    if missing_skills:
        suggestions.append(
            "Review the missing job skills: "
            + ", ".join(missing_skills)
            + ". Include relevant skills only when you genuinely "
              "have the knowledge or experience."
        )

    if not suggestions:
        suggestions.append(
            "Your resume covers the basic checks. Continue "
            "improving project descriptions and achievements."
        )

    return suggestions