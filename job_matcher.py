
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_match(resume_text, job_description):

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    match_percentage = round(similarity * 100, 2)

    return match_percentage


def compare_skills(resume_skills, job_skills):

    resume_set = set(
        skill.lower() for skill in resume_skills
    )

    job_set = set(
        skill.lower() for skill in job_skills
    )

    matched_skills = resume_set.intersection(job_set)

    missing_skills = job_set.difference(resume_set)

    return sorted(matched_skills), sorted(missing_skills)
