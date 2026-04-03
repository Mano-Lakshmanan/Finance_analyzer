import nltk
from nltk.tokenize import sent_tokenize, word_tokenize
from nltk.corpus import stopwords

nltk.download('punkt')
nltk.download('stopwords')


def preprocess(text):

    sentences = sent_tokenize(text)

    stop_words = set(stopwords.words("english"))

    clean_sentences = []

    for sentence in sentences:

        words = word_tokenize(sentence.lower())

        words = [w for w in words if w.isalnum() and w not in stop_words]

        clean_sentence = " ".join(words)

        clean_sentences.append(clean_sentence)

    return sentences, clean_sentences