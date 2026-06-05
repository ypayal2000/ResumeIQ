import streamlit as st
from src.resume_parser import extract_resume_text
from src.regex_extractor import extract_basic_details
from src.text_cleaner import preprocess_text
from src.skill_extractor import compare_skills
from src.tfidf_matcher import calculate_tfidf_similarity
from src.embedding_matcher import calculate_embedding_similarity
from src.ats_scorer import (
    calculate_final_ats_score,
    get_candidate_status,
    generate_recommendation
)


st.set_page_config(
    page_title="ResumeIQ",
    page_icon="📄",
    layout="wide"
)


st.title("ResumeIQ - NLP Based Resume Analyzer")

st.write(
    "Upload a resume and paste a job description. "
    "The system will analyze resume text using NLP techniques."
)


uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf", "docx"]
)

job_description = st.text_area(
    "Paste Job Description",
    height=200
)


if st.button("Analyze Resume"):
    if uploaded_file is None:
        st.error("Please upload a resume file.")

    elif not job_description.strip():
        st.error("Please paste a job description.")

    else:
        try:
            resume_text = extract_resume_text(uploaded_file)

            basic_details = extract_basic_details(resume_text)

            cleaned_resume_text = preprocess_text(resume_text)
            cleaned_jd_text = preprocess_text(job_description)

            skill_result = compare_skills(cleaned_resume_text, cleaned_jd_text)

            tfidf_score = calculate_tfidf_similarity(
                cleaned_resume_text,
                cleaned_jd_text
            )

            embedding_score = calculate_embedding_similarity(
                cleaned_resume_text,
                cleaned_jd_text
            )

            final_ats_score = calculate_final_ats_score(
                skill_result["skill_match_percentage"],
                tfidf_score,
                embedding_score
            )

            candidate_status = get_candidate_status(final_ats_score)

            recommendation = generate_recommendation(
                final_ats_score,
                skill_result["missing_skills"]
            )

            st.success("Resume text extracted successfully.")

            st.subheader("Final ATS Dashboard")

            col_score1, col_score2, col_score3, col_score4 = st.columns(4)

            with col_score1:
                st.metric(
                    label="Final ATS Score",
                    value=f"{final_ats_score}%"
                )

            with col_score2:
                st.metric(
                    label="Skill Score",
                    value=f"{skill_result['skill_match_percentage']}%"
                )

            with col_score3:
                st.metric(
                    label="Semantic Score",
                    value=f"{embedding_score}%"
                )

            with col_score4:
                st.metric(
                    label="TF-IDF Score",
                    value=f"{tfidf_score}%"
                )

            st.write("Candidate Status:", candidate_status)
            st.write("Recommendation:", recommendation)

            st.subheader("Extracted Basic Details")

            col1, col2 = st.columns(2)

            with col1:
                st.write("Email:", basic_details["email"])
                st.write("Phone:", basic_details["phone"])
                st.write("Experience:", basic_details["experience"])

            with col2:
                st.write("LinkedIn:", basic_details["linkedin"])
                st.write("GitHub:", basic_details["github"])

            st.subheader("Skill Matching Result")

            st.metric(
                label="Skill Match Score",
                value=f"{skill_result['skill_match_percentage']}%"
            )

            col3, col4 = st.columns(2)

            with col3:
                st.write("Matched Skills")
                st.write(skill_result["matched_skills"])

            with col4:
                st.write("Missing Skills")
                st.write(skill_result["missing_skills"])

            st.write("Resume Skills:", skill_result["resume_skills"])
            st.write("JD Required Skills:", skill_result["jd_skills"])

            st.subheader("TF-IDF Similarity Result")

            st.metric(
                label="TF-IDF Resume-JD Similarity",
                value=f"{tfidf_score}%"
            )

            st.subheader("Embedding Similarity Result")

            st.metric(
                label="Semantic Resume-JD Similarity",
                value=f"{embedding_score}%"
            )

            st.subheader("Extracted Resume Text")
            st.text_area(
                "Resume Text",
                resume_text,
                height=300
            )

            st.subheader("Job Description")
            st.text_area(
                "JD Text",
                job_description,
                height=200
            )

            st.subheader("Preprocessed Resume Text")
            st.text_area(
                "Cleaned Resume Text",
                cleaned_resume_text,
                height=250
            )

            st.subheader("Preprocessed Job Description")
            st.text_area(
                "Cleaned JD Text",
                cleaned_jd_text,
                height=250
            )

        except Exception as e:
            st.error(f"Error while processing resume: {e}")