
import streamlit as st

from resume_parser import extract_resume_text
from skill_extractor import extract_skills, get_all_skills
from job_matcher import calculate_match, compare_skills
from skill_gap import analyse_skill_gaps
from recommendations import recommend_jobs
from report_generator import generate_report
from ats_analyzer import analyse_ats
from resume_improver import generate_resume_suggestions
from job_comparator import compare_multiple_jobs
st.set_page_config(
    page_title="Resume & Job Matcher",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume & Job Matcher")

st.write(
    "Analyse your resume and discover suitable job opportunities."
)

st.sidebar.title("🎯 Career Assistant")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Resume Analysis",
        "Job Matching",
        "Job Recommendations",
        "Multiple Job Comparison"
    ]
)

# Store uploaded resume information
if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "resume_skills" not in st.session_state:
    st.session_state.resume_skills = []


# HOME PAGE
if page == "Home":

    st.header("Welcome to Resume & Job Matcher")

    st.write("""
    Our AI-powered application helps job seekers:

    - Analyse resumes
    - Extract technical skills
    - Compare resumes with job descriptions
    - Calculate matching scores
    - Identify missing skills
    """)

    st.info("Upload your resume to begin your analysis.")


# RESUME ANALYSIS PAGE
elif page == "Resume Analysis":

    st.header("📄 Resume Analysis")

    uploaded_file = st.file_uploader(
        "Upload your resume",
        type=["pdf", "docx", "txt"]
    )

    if uploaded_file:

        resume_text = extract_resume_text(uploaded_file)

        if resume_text.startswith("Error reading"):
            st.error(resume_text)

        elif not resume_text.strip():
            st.warning("No text found in the uploaded resume.")

        else:

            st.session_state.resume_text = resume_text

            st.success("Resume uploaded and analysed!")

            st.subheader("Extracted Resume Text")

            with st.expander("View Resume Content"):
                st.text(resume_text)

            skills = extract_skills(resume_text)

            st.session_state.resume_skills = get_all_skills(skills)

            st.subheader("Identified Skills")

            if skills:

                for category, skill_list in skills.items():

                    st.markdown(f"### {category}")

                    st.write(", ".join(skill_list))

                st.success(
                    f"Identified {len(st.session_state.resume_skills)} skills!"
                )

            else:
                st.warning("No matching skills found.")


# JOB MATCHING PAGE
elif page == "Job Matching":

    st.header("🤖 Resume and Job Matching")

    st.write(
        "Compare your uploaded resume with your desired job description."
    )

    job_description = st.text_area(
        "Paste the job description here:",
        height=250,
        placeholder="Enter job requirements, skills and qualifications..."
    )

    if st.button("Analyse Job Match", type="primary"):

        if not st.session_state.resume_text:

            st.warning("Please upload your resume in Resume Analysis first.")

        elif not job_description.strip():

            st.warning("Please enter a job description.")

        else:

            score = calculate_match(
                st.session_state.resume_text,
                job_description
            )

            job_skill_groups = extract_skills(job_description)

            job_skills = get_all_skills(job_skill_groups)

            matched, missing = compare_skills(
                st.session_state.resume_skills,
                job_skills
            )

            st.divider()

            st.subheader("Match Analysis Results")

            st.metric(
                "Resume - Job Similarity",
                f"{score}%"
            )

            st.progress(score / 100)

            col1, col2 = st.columns(2)

            with col1:

                st.subheader("✅ Matched Skills")

                if matched:
                    for skill in matched:
                        st.success(skill)
                else:
                    st.info("No matched skills found.")

            with col2:

                st.subheader("⚠️ Missing Skills")

                if missing:
                    for skill in missing:
                        st.warning(skill)
                else:
                    st.success("No missing skills found!")

            st.divider()

            st.subheader("📚 Personalised Learning Recommendations")

            if missing:

                learning_plan = analyse_skill_gaps(missing)

                for item in learning_plan:

                    with st.expander(
                        f"Learn: {item['skill'].title()}"
                    ):

                        st.write(item["suggestion"])

            else:

                st.success(
                    "You have covered all identified job skills!"
                )

            
            st.divider()

            st.subheader("📊 Visual Skill Analysis")

            chart_data = {
                "Matched Skills": [len(matched)],
                "Missing Skills": [len(missing)]
            }

            st.bar_chart(chart_data)

            total_skills = len(matched) + len(missing)

            if total_skills > 0:
                coverage = (len(matched) / total_skills) * 100

                st.metric(
                    "Skill Coverage",
                    f"{coverage:.1f}%"
                )
            st.subheader("📄 Download Resume Analysis Report")

            pdf_data = generate_report(
                score,
                matched,
                missing,
                recommend_jobs(st.session_state.resume_skills),
                analyse_skill_gaps(missing)
            )

            st.download_button(
                label="Download PDF Report",
                data=pdf_data,
                file_name="Resume_Analysis_Report.pdf",
                mime="application/pdf"
            )
            st.info(
                "The similarity score is an estimate based on text "
                "similarity, not a hiring or selection probability."
            )
            st.divider()

            st.header("📋 ATS Resume Analysis")

            ats_score, section_results, ats_suggestions = analyse_ats(
                st.session_state.resume_text
            )

            st.metric(
                "Resume Completeness Score",
                f"{ats_score}%"
            )

            st.subheader("Resume Section Analysis")

            for section, found in section_results.items():

                if found:
                    st.success(f"✅ {section} - Found")
                else:
                    st.warning(f"⚠️ {section} - Not clearly identified")

            st.subheader("💡 Improvement Suggestions")

            if ats_suggestions:
                for suggestion in ats_suggestions:
                    st.write("• " + suggestion)
            else:
                st.success("All checked sections were identified!")
            # RESUME IMPROVEMENT SUGGESTIONS

            st.divider()

            st.header("✨ Resume Improvement Suggestions")

            resume_suggestions = generate_resume_suggestions(
                st.session_state.resume_text,
                job_description,
                missing
            )

            for suggestion in resume_suggestions:
                st.info(suggestion)
# JOB RECOMMENDATIONS PAGE
elif page == "Job Recommendations":

    st.header("🎯 Smart Job Recommendations")

    st.write(
        "Discover suitable career roles based on your resume skills."
    )

    if not st.session_state.resume_skills:

        st.warning(
            "Please upload your resume in Resume Analysis first."
        )

    else:

        recommendations = recommend_jobs(
            st.session_state.resume_skills
        )

        st.subheader("Recommended Career Roles")

        for index, job in enumerate(recommendations, start=1):

            with st.expander(
                f"{index}. {job['role']} - {job['score']}%"
            ):

                st.write("Skill Coverage")

                st.progress(job["score"] / 100)

                st.success(
                    "Matched Skills: " +
                    ", ".join(job["matched_skills"])
                    if job["matched_skills"]
                    else "No matched skills"
                )

                st.warning(
                    "Missing Skills: " +
                    ", ".join(job["missing_skills"])
                    if job["missing_skills"]
                    else "No missing skills"
                )

        st.info(
            "Recommendations are based on skill coverage "
            "and are not guarantees of job selection."
        )

# ABOUT PAGE
elif page == "About":

    st.header("About This Project")

    st.write("""
    Resume & Job Matcher is an AI-powered career assistance system.

    Technologies used:

    - Python
    - Streamlit
    - Natural Language Processing
    - Scikit-learn
    - TF-IDF
    - Cosine Similarity
    """)

# MULTIPLE JOB COMPARISON PAGE
elif page == "Multiple Job Comparison":

    st.header("📊 Multiple Job Description Comparison")

    st.write(
        "Compare your uploaded resume with multiple job descriptions "
        "and discover which roles match your skills."
    )

    # Check whether resume is uploaded
    if not st.session_state.resume_text:

        st.warning(
            "Please upload your resume in Resume Analysis first."
        )

    else:

        st.subheader("📝 Enter Job Descriptions")

        st.info(
            "Enter at least two job descriptions to compare your resume."
        )

        # Job 1
        st.markdown("### Job 1")

        job1_title = st.text_input(
            "Job 1 Title",
            value="Python Developer",
            key="compare_job1_title"
        )

        job1_description = st.text_area(
            "Python Developer Job Description",
            height=150,
            placeholder="Enter Python Developer requirements and skills...",
            key="compare_job1_description"
        )

        st.divider()

        # Job 2
        st.markdown("### Job 2")

        job2_title = st.text_input(
            "Job 2 Title",
            value="Java Developer",
            key="compare_job2_title"
        )

        job2_description = st.text_area(
            "Java Developer Job Description",
            height=150,
            placeholder="Enter Java Developer requirements and skills...",
            key="compare_job2_description"
        )

        st.divider()

        # Job 3
        st.markdown("### Job 3")

        job3_title = st.text_input(
            "Job 3 Title",
            value="Data Analyst",
            key="compare_job3_title"
        )

        job3_description = st.text_area(
            "Data Analyst Job Description",
            height=150,
            placeholder="Enter Data Analyst requirements and skills...",
            key="compare_job3_description"
        )

        st.divider()

        # Compare button
        if st.button(
            "🔍 Compare All Jobs",
            type="primary",
            use_container_width=True
        ):

            # Collect job descriptions
            job_descriptions = [
                {
                    "title": job1_title,
                    "description": job1_description
                },
                {
                    "title": job2_title,
                    "description": job2_description
                },
                {
                    "title": job3_title,
                    "description": job3_description
                }
            ]

            # Remove incomplete job entries
            valid_jobs = [
                job for job in job_descriptions
                if job["title"].strip()
                and job["description"].strip()
            ]

            if len(valid_jobs) < 2:

                st.warning(
                    "Please enter at least two complete job descriptions."
                )

            else:

                # Compare all valid jobs
                results = compare_multiple_jobs(
                    st.session_state.resume_text,
                    valid_jobs
                )

                if not results:

                    st.warning("No comparison results available.")

                else:

                    st.session_state.multiple_job_results = results

        # Display saved comparison results
        if st.session_state.get("multiple_job_results"):

            results = st.session_state.multiple_job_results

            st.divider()

            st.header("🏆 Job Comparison Results")

            st.write(
                "The following jobs are ranked by resume-job "
                "text similarity."
            )

            # Display overall ranking
            for rank, item in enumerate(results, start=1):

                with st.expander(
                    f"{rank}. {item['role']} - "
                    f"{item['score']}% Similarity",
                    expanded=(rank == 1)
                ):

                    # Similarity and coverage metrics
                    col1, col2 = st.columns(2)

                    with col1:

                        st.metric(
                            "Resume-Job Similarity",
                            f"{item['score']}%"
                        )

                    with col2:

                        st.metric(
                            "Skill Coverage",
                            f"{item['coverage']}%"
                        )

                    # Similarity progress
                    st.write("Text Similarity")

                    st.progress(
                        max(
                            0.0,
                            min(float(item["score"]) / 100, 1.0)
                        )
                    )

                    st.divider()

                    # Matched and missing skills
                    skill_col1, skill_col2 = st.columns(2)

                    with skill_col1:

                        st.subheader("✅ Matched Skills")

                        if item["matched_skills"]:

                            for skill in item["matched_skills"]:
                                st.success(skill)

                        else:

                            st.info("No matched skills found.")

                    with skill_col2:

                        st.subheader("⚠️ Missing Skills")

                        if item["missing_skills"]:

                            for skill in item["missing_skills"]:
                                st.warning(skill)

                        else:

                            st.success("No missing skills found!")

                    st.divider()

                    # Learning recommendations
                    st.subheader("📚 Learning Recommendations")

                    if item["missing_skills"]:

                        learning_plan = analyse_skill_gaps(
                            item["missing_skills"]
                        )

                        for learning_item in learning_plan:

                            with st.expander(
                                f"Learn: {learning_item['skill'].title()}"
                            ):

                                st.write(
                                    learning_item["suggestion"]
                                )

                    else:

                        st.success(
                            "You have covered all identified job skills!"
                        )

            st.divider()

            st.caption(
                "Note: Text similarity and skill coverage are different "
                "measurements. Neither represents a hiring probability."
            )
