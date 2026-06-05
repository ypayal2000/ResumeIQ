import streamlit as st
from src.resume_parser import extract_resume_text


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

            st.success("Resume text extracted successfully.")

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

        except Exception as e:
            st.error(f"Error while processing resume: {e}")