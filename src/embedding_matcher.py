from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model = SentenceTransformer("all-MiniLM-L6-v2")


def calculate_embedding_similarity(resume_text, jd_text):
    """
    Calculate semantic similarity between resume and JD using sentence embeddings.
    """

    resume_embedding = model.encode([resume_text])
    jd_embedding = model.encode([jd_text])

    similarity_score = cosine_similarity(
        resume_embedding,
        jd_embedding
    )[0][0]

    similarity_percentage = round(similarity_score * 100, 2)

    return similarity_percentage