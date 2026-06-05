def get_skill_keywords():
    """
    Common technical skills list.
    Later we can increase this list as per job roles.
    """

    skills = [
        "python",
        "java",
        "sql",
        "mysql",
        "postgresql",
        "mongodb",

        "flask",
        "django",
        "fastapi",
        "streamlit",
        "rest api",
        "api",

        "pandas",
        "numpy",
        "scikit-learn",
        "sklearn",
        "matplotlib",
        "seaborn",

        "machine learning",
        "deep learning",
        "nlp",
        "natural language processing",
        "text preprocessing",
        "tokenization",
        "lemmatization",
        "stemming",
        "regex",
        "spacy",
        "nltk",
        "tf-idf",
        "tfidf",
        "embeddings",
        "sentence transformers",

        "langchain",
        "rag",
        "llm",
        "openai",
        "ollama",
        "chroma",
        "chromadb",
        "faiss",
        "pinecone",

        "aws",
        "s3",
        "lambda",
        "docker",
        "kubernetes",
        "git",
        "github",
        "ci/cd",
        "mlflow",

        "html",
        "css",
        "javascript",
        "angular",
        "angularjs",
        "react"
    ]

    return skills


def extract_skills(text):
    """
    Extract skills from text using keyword matching.
    """

    text = text.lower()

    skill_keywords = get_skill_keywords()

    found_skills = []

    for skill in skill_keywords:
        if skill in text:
            found_skills.append(skill)

    return sorted(list(set(found_skills)))


def compare_skills(resume_text, jd_text):
    """
    Compare resume skills with JD required skills.
    """

    resume_skills = extract_skills(resume_text)
    jd_skills = extract_skills(jd_text)

    matched_skills = []

    missing_skills = []

    for skill in jd_skills:
        if skill in resume_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    if len(jd_skills) > 0:
        skill_match_percentage = round((len(matched_skills) / len(jd_skills)) * 100, 2)
    else:
        skill_match_percentage = 0

    result = {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "skill_match_percentage": skill_match_percentage
    }

    return result