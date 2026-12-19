import re

def analyse_ats(resume_text):

    text = re.sub(r"\s+", " ", resume_text.lower())

    sections = {
        "Contact Information": [
            r'[\w.+-]+@[\w.-]+\.[a-z]{2,}',
            r'(?:\+91[-\s]?)?[6-9]\d{9}\b',
            r'linkedin\.com',
            r'github\.com'
        ],

        "Education": [
            r'\beducation\b',
            r'\bb\.?tech\b',
            r'\bbachelor\b',
            r'\bdegree\b',
            r'\bcollege\b',
            r'\buniversity\b'
        ],

        "Technical Skills": [
            r'\btechnical skills?\b',
            r'\bskills?\b',
            r'\bprogramming languages?\b'
        ],

        "Projects": [
            r'\bprojects?\b',
            r'\bacademic projects?\b',
            r'\bproject work\b'
        ],

        "Experience": [
            r'\bexperience\b',
            r'\binternship\b',
            r'\bwork history\b'
        ],

        "Certifications": [
            r'\bcertifications?\b',
            r'\bcertificates?\b',
            r'\bcourses completed\b'
        ]
    }

    section_results = {}

    for section, patterns in sections.items():

        found = any(
            re.search(pattern, text)
            for pattern in patterns
        )

        section_results[section] = found

    total_sections = len(sections)

    completed_sections = sum(section_results.values())

    ats_score = round(
        (completed_sections / total_sections) * 100
    )

    suggestions = []

    for section, found in section_results.items():

        if not found:
            suggestions.append(
                f"Consider adding a clear {section} section."
            )

    return ats_score, section_results, suggestions