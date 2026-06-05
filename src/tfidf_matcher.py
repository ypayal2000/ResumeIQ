from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_tfidf_similarity(resume_text, jd_text):
    """
    Calculate similarity between resume and JD using TF-IDF + cosine similarity.
    """

    documents = [resume_text, jd_text]

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity_score = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0]

    similarity_percentage = round(similarity_score * 100, 2)

    return similarity_percentage