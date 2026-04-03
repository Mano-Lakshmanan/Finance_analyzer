from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np


def summarize(sentences, clean_sentences, top_n=2):

    clean_sentences = [s for s in clean_sentences if s.strip() != ""]

    if len(clean_sentences) == 0:
        return "Summary not available"

    vectorizer = TfidfVectorizer()

    tfidf_matrix = vectorizer.fit_transform(clean_sentences)

    scores = tfidf_matrix.sum(axis=1)

    ranked = np.argsort(scores, axis=0)[::-1]

    summary = []

    for i in range(min(top_n, len(sentences))):
        summary.append(sentences[ranked[i, 0]])

    return " ".join(summary)