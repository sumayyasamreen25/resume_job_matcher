
from skill_gap import analyse_skill_gaps

missing_skills = [
    "git",
    "react",
    "machine learning",
    "mysql"
]

results = analyse_skill_gaps(missing_skills)

print("\n====== SKILL GAP ANALYSIS ======\n")

for item in results:

    print("Missing Skill:", item["skill"])

    print("Learning Suggestion:", item["suggestion"])

    print("--------------------------------")

print("\nSkill Gap Analysis Completed!")
