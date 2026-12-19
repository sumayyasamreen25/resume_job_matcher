
from recommendations import recommend_jobs

my_skills = [
    "python",
    "java",
    "html",
    "css",
    "sql"
]

results = recommend_jobs(my_skills)

print("\n====== JOB RECOMMENDATIONS ======\n")

for job in results:

    print("Job Role:", job["role"])

    print("Matching Score:", job["score"], "%")

    print("Matched Skills:", job["matched_skills"])

    print("Missing Skills:", job["missing_skills"])

    print("--------------------------------")
