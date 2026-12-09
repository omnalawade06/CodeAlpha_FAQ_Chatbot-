
import pandas as pd
import re
import nltk

from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from nltk.stem import PorterStemmer

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQ dataset
data = pd.read_csv("faq_dataset.csv")

questions = data["question"].tolist()
answers = data["answer"].tolist()

# NLP preprocessing tools
stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)

    tokens = word_tokenize(text)

    tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    tokens = [
        stemmer.stem(word)
        for word in tokens
    ]

    return " ".join(tokens)

# Preprocess FAQ questions
processed_questions = [
    preprocess_text(q) for q in questions
]

# TF-IDF vectorization
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(processed_questions)

# Find the best matching answer
def get_answer(user_question):

    processed_input = preprocess_text(user_question)

    user_vector = vectorizer.transform([processed_input])

    similarity = cosine_similarity(
        user_vector, faq_vectors
    )

    best_match = similarity.argmax()
    score = similarity[0][best_match]

    if score < 0.2:
        return "Sorry, I don't understand your question."

    return answers[best_match]


# Test chatbot
if __name__ == "__main__":

    while True:
        question = input("You: ")

        if question.lower() == "exit":
            break

        response = get_answer(question)

        print("Bot:", response)
