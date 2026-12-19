from job_matcher import calculate_match, compare_skills
from skill_extractor import extract_skills, get_all_skills


def compare_multiple_jobs(resume_text, job_descriptions):

    results = []

    # Extract skills from the uploaded resume
    resume_skill_groups = extract_skills(resume_text)
    resume_skills = get_all_skills(resume_skill_groups)

    for job in job_descriptions:

        title = job["title"]
        description = job["description"]

        if not title.strip() or not description.strip():
            continue

        # Calculate text similarity
        score = calculate_match(
            resume_text,
            description
        )

        # Extract job-specific skills
        job_skill_groups = extract_skills(description)
        job_skills = get_all_skills(job_skill_groups)

        # Compare resume and job skills
        matched, missing = compare_skills(
            resume_skills,
            job_skills
        )

        total_skills = len(matched) + len(missing)

        coverage = (
            len(matched) / total_skills * 100
            if total_skills > 0 else 0
        )

        results.append({
            "role": title,
            "score": score,
            "matched_skills": matched,
            "missing_skills": missing,
            "coverage": round(coverage, 1)
        })

    # Rank by text similarity
    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results