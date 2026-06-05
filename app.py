import streamlit as st
from src.resume_parser import extract_resume_text
from src.regex_extractor import extract_basic_details
from src.text_cleaner import preprocess_text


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

            st.success("Resume text extracted successfully.")
            st.subheader("Extracted Basic Details")

            col1, col2 = st.columns(2)

            with col1:
                st.write("Email:", basic_details["email"])
                st.write("Phone:", basic_details["phone"])
                st.write("Experience:", basic_details["experience"])

            with col2:
                st.write("LinkedIn:", basic_details["linkedin"])
                st.write("GitHub:", basic_details["github"])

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