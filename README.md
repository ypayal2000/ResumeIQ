# ResumeIQ - NLP Based Resume and Job Description Analyzer

ResumeIQ is an NLP-based resume screening application that compares a candidate resume with a job description and generates an ATS-style matching score.

The system extracts resume information, performs text preprocessing, identifies skills, calculates similarity scores using TF-IDF and embeddings, and finally generates a candidate match recommendation.

---

## Problem Statement

Recruiters receive many resumes for a single job opening. Manually checking every resume against the job description takes time and can miss important details.

ResumeIQ helps automate this process by analyzing resumes using NLP techniques and comparing them with the job description.

---

## Features

- Upload resume in PDF or DOCX format
- Paste job description
- Extract resume text
- Extract basic candidate details using regex
- Extract email, phone number, LinkedIn, GitHub, and experience
- Clean and preprocess text using NLTK and spaCy
- Extract technical skills from resume and JD
- Show matched and missing skills
- Calculate TF-IDF similarity score
- Calculate embedding-based semantic similarity score
- Generate final ATS score
- Show candidate status and recommendation

---

## Tech Stack

- Python
- Streamlit
- Regex
- NLTK
- spaCy
- Scikit-learn
- TF-IDF
- Sentence Transformers
- PyPDF2
- python-docx

---

## NLP Concepts Used

### 1. Regex

Regex is used to extract structured information from unstructured resume text.

Examples:

- Email address
- Phone number
- LinkedIn URL
- GitHub URL
- Years of experience

---

### 2. Text Preprocessing

Text preprocessing is used to clean resume and job description text before matching.

Steps used:

- Lowercasing
- Removing extra spaces
- Removing special characters
- Tokenization
- Stopword removal
- Lemmatization

---

### 3. NLTK

NLTK is used for basic NLP processing such as:

- Tokenization
- Stopword removal

---

### 4. spaCy

spaCy is used for advanced NLP preprocessing such as:

- Lemmatization
- Language processing pipeline

---

### 5. TF-IDF

TF-IDF is used to convert resume and job description text into numerical vectors.

After vectorization, cosine similarity is used to calculate keyword-based similarity between the resume and JD.

---

### 6. Embeddings

Sentence Transformer embeddings are used to calculate semantic similarity.

This helps the system understand meaning, not just exact keyword matching.

Example:

Resume says:

```text
Built REST APIs using Flask

JD says:

```text
Experience in backend API development