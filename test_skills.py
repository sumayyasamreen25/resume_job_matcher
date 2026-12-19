
print("Starting Skill Extraction Test...")

from skill_extractor import extract_skills, get_all_skills

sample_resume = """
I know Python, Java, HTML, CSS and SQL.
I have knowledge of Machine Learning.
I use GitHub and VS Code.
My strengths are communication and teamwork.
"""

skills = extract_skills(sample_resume)

print("\n========== SKILL ANALYSIS ==========\n")

for category, skill_list in skills.items():
    print(category, ":", ", ".join(skill_list))

print("\n========== ALL IDENTIFIED SKILLS ==========")

print(get_all_skills(skills))

print("\nTest completed successfully!")
