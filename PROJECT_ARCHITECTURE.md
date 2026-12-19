# AI Resume & Job Matcher – System Architecture

## 1. Architecture Overview

The AI Resume & Job Matcher follows a modular application architecture. Each Python module performs a specific task, making the application easier to maintain and extend.

## 2. System Architecture Diagram

```mermaid
flowchart TD
    A["User"] --> B["Streamlit Interface - app.py"]

    B --> C["Resume Upload"]
    C --> D["Resume Parser"]

    D --> E["Extracted Resume Text"]
    E --> F["Skill Extractor"]

    F --> G["Resume Skills"]

    G --> H["Job Matching Module"]
    E --> H
    I["Job Description"] --> H

    H --> J["TF-IDF and Cosine Similarity"]
    H --> K["Matched and Missing Skills"]

    K --> L["Skill Gap Analysis"]
    L --> M["Learning Recommendations"]

    E --> N["ATS-style Analyzer"]
    E --> O["Resume Improvement Module"]

    I --> P["Multiple Job Comparator"]
    G --> P

    P --> Q["Ranked Job Results"]

    H --> R["PDF Report Generator"]
    M --> R

    J --> S["Results Dashboard"]
    K --> S
    M --> S
    N --> S
    O --> S
    Q --> S
    R --> S

    S --> T["User Views and Downloads Results"]
```

## 3. Architecture Components

### A. Presentation Layer
**Technology:** Streamlit

File: `app.py`

Responsibilities:
- Provides the user interface.
- Accepts resume uploads.
- Accepts job descriptions.
- Displays comparison results.
- Shows charts and recommendations.
- Provides PDF download functionality.

### B. Resume Processing Layer

File: `resume_parser.py`

Responsibilities:
- Accepts PDF and DOCX resumes.
- Extracts text from uploaded documents.
- Passes extracted content to other modules.

### C. Skill Extraction Layer

File: `skill_extractor.py`

Responsibilities:
- Identifies technical skills.
- Organises extracted skills.
- Compares skills against job requirements.

### D. Job Matching Layer

File: `job_matcher.py`

Responsibilities:
- Compares resume text with job description text.
- Calculates similarity using TF-IDF and cosine similarity.
- Identifies matched and missing skills.

### E. Skill Gap Analysis Layer

File: `skill_gap.py`

Responsibilities:
- Identifies missing technical skills.
- Generates learning suggestions.
- Helps users understand areas for improvement.

### F. ATS-style Analysis Layer

File: `ats_analyzer.py`

Responsibilities:
- Checks important resume sections.
- Identifies missing sections.
- Calculates a resume completeness score.

### G. Resume Improvement Layer

File: `resume_improver.py`

Responsibilities:
- Checks for professional summary.
- Checks project descriptions.
- Identifies missing resume elements.
- Generates rule-based improvement suggestions.

### H. Multiple Job Comparison Layer

File: `job_comparator.py`

Responsibilities:
- Compares one resume against multiple job descriptions.
- Calculates similarity scores for each job.
- Identifies matched and missing skills for each role.
- Calculates skill coverage.
- Ranks jobs by text similarity.

### I. Report Generation Layer

File: `report_generator.py`

Responsibilities:
- Creates a PDF report.
- Includes similarity scores.
- Displays matched and missing skills.
- Includes recommended roles and learning suggestions.

## 4. Complete Application Workflow

1. The user opens the Streamlit application.
2. The user uploads a resume.
3. The Resume Parser extracts text.
4. The Skill Extractor identifies technical skills.
5. The user enters a job description.
6. The Job Matcher calculates text similarity.
7. The system identifies matched and missing skills.
8. The Skill Gap module generates learning recommendations.
9. The ATS-style Analyzer checks resume completeness.
10. The Resume Improver generates improvement suggestions.
11. The Multiple Job Comparator evaluates different job descriptions.
12. The Report Generator creates a downloadable PDF.
13. The Streamlit interface displays the final results.

## 5. Algorithms and Techniques Used

| Technique | Purpose |
|---|---|
| TF-IDF | Converts text into numerical feature vectors |
| Cosine Similarity | Measures similarity between resume and job description |
| Keyword Matching | Identifies technical skills |
| Regular Expressions | Checks resume sections and patterns |
| Rule-based Analysis | Generates improvement suggestions |
| Sorting | Ranks multiple job results |
| Streamlit | Displays the interactive application |

## 6. Project Outcome

The system provides an interactive platform for resume analysis, job comparison, skill-gap identification, learning recommendations, and PDF report generation.

**Note:** This implementation uses TF-IDF, keyword matching, and rule-based techniques. It does not currently use a generative AI model or an external employer ATS engine.