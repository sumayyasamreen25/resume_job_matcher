
print("Starting Job Matcher Test...")

from job_matcher import calculate_match, compare_skills

resume = """
Python Java HTML CSS SQL
Machine Learning
Communication and teamwork
"""

job_description = """
We are looking for a Python developer.
Required skills: Python, Java, SQL,
Machine Learning, Git, React.
"""

score = calculate_match(resume, job_description)

resume_skills = [
    "python", "java", "html", "css",
    "sql", "machine learning"
]

job_skills = [
    "python", "java", "sql",
    "machine learning", "git", "react"
]

matched, missing = compare_skills(
    resume_skills, job_skills
)

print("\n========== JOB MATCH ANALYSIS ==========")

print("Match Percentage:", score, "%")

print("\nMatched Skills:")
print(matched)

print("\nMissing Skills:")
print(missing)

print("\nAnalysis Completed!")
