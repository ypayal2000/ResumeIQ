import re
import nltk
import spacy
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize


nltk.download("punkt")
nltk.download("stopwords")

nlp = spacy.load("en_core_web_sm")


def basic_clean_text(text):
    """
    Basic text cleaning.
    """

    text = text.lower()

    text = re.sub(r"\n+", " ", text)

    text = re.sub(r"[^a-zA-Z0-9\s.+#]", " ", text)

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def remove_stopwords(text):
    """
    Remove common English stopwords using NLTK.
    """

    stop_words = set(stopwords.words("english"))

    tokens = word_tokenize(text)

    filtered_tokens = []

    for token in tokens:
        if token not in stop_words:
            filtered_tokens.append(token)

    return " ".join(filtered_tokens)


def lemmatize_text(text):
    """
    Convert words into their base form using spaCy.
    Example:
    running -> run
    developed -> develop
    """

    doc = nlp(text)

    lemmatized_tokens = []

    for token in doc:
        if not token.is_stop and not token.is_punct:
            lemmatized_tokens.append(token.lemma_)

    return " ".join(lemmatized_tokens)


def preprocess_text(text):
    """
    Full preprocessing pipeline.
    """

    cleaned_text = basic_clean_text(text)

    no_stopword_text = remove_stopwords(cleaned_text)

    lemmatized_text = lemmatize_text(no_stopword_text)

    return lemmatized_text