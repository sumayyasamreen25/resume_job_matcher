# AI Resume & Job Matcher

## Project Overview

AI Resume & Job Matcher is a Python-based web application developed using Streamlit. It analyses uploaded resumes, identifies technical skills, compares resumes with job descriptions, and helps users understand their skill gaps.

The application also provides resume completeness analysis, improvement suggestions, job recommendations, and downloadable PDF reports.

## Features

1. **Resume Parsing:** Extracts text from PDF and DOCX resumes.
2. **Skill Extraction:** Identifies technical skills from uploaded resumes.
3. **Job Matching:** Calculates resume-job text similarity using TF-IDF and cosine similarity.
4. **Skill Gap Analysis:** Identifies matched and missing skills.
5. **Visual Dashboard:** Displays skill comparison charts and coverage percentages.
6. **Learning Recommendations:** Suggests learning areas based on missing skills.
7. **PDF Report Generation:** Generates downloadable resume analysis reports.
8. **ATS-Style Analysis:** Checks important resume sections and provides completeness suggestions.
9. **Resume Improvement Suggestions:** Provides rule-based recommendations to improve resume content.
10. **Multiple Job Comparison:** Compares one resume against multiple job descriptions and ranks the results.

## Technologies Used

- Python
- Streamlit
- Scikit-learn
- TF-IDF
- Cosine Similarity
- PyPDF2
- Python-docx
- ReportLab

## Project Structure

```text
Resume_Job_Matcher/
│
├── app.py
├── resume_parser.py
├── skill_extractor.py
├── job_matcher.py
├── recommendations.py
├── skill_gap.py
├── report_generator.py
├── ats_analyzer.py
├── resume_improver.py
├── job_comparator.py
├── requirements.txt
├── README.md
│
└── venv/
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the project folder

```bash
cd Resume_Job_Matcher
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows PowerShell:

```bash
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## How to Use

1. Open the application.
2. Upload your resume in the Resume Analysis section.
3. Review the extracted skills.
4. Navigate to Job Matching.
5. Paste a job description and analyse the match.
6. Review matched skills and missing skills.
7. Explore learning recommendations.
8. Download the PDF analysis report.
9. Check ATS-style resume completeness and improvement suggestions.
10. Open Multiple Job Comparison to compare your resume against different roles.

## Project Objective

The main objective is to simplify resume evaluation and job preparation by helping users understand how their existing skills relate to job requirements and identify areas for improvement.

## Future Enhancements

- Integration with a generative AI model for contextual resume feedback.
- Resume formatting and editing recommendations.
- Job description collection from verified job portals.
- More advanced skill extraction using NLP.
- Resume version comparison.
- Personalised learning resource integration.

## Important Note

Resume-job similarity and skill coverage are estimates based on the implemented algorithms and skill database. The ATS-style checker is a basic resume completeness tool, not an actual employer ATS system. These results do not predict recruitment or selection outcomes.