import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Sample dataset
messages = [
    "Congratulations you won a lottery",
    "Claim your free prize now",
    "Win cash reward today",
    "Exclusive offer click now",
    "You have been selected as winner",

    "Let's meet tomorrow",
    "Project meeting at 10 AM",
    "Please send the report",
    "Are you available today",
    "Thank you for your help"
]

labels = [
    "spam", "spam", "spam", "spam", "spam",
    "ham", "ham", "ham", "ham", "ham"
]

# TF-IDF
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(messages)

# Train model
model = MultinomialNB()
model.fit(X, labels)

def predict_spam(text):
    text_vector = vectorizer.transform([text])
    prediction = model.predict(text_vector)
    return prediction[0]