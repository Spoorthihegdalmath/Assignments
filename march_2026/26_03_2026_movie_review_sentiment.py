# Date: 26/03/2026
# Assignment: Movie Review Analyzer

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline
import re
import string

def preprocess_text(text):
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
    return text

def main():
    print("--- Movie Review Analyzer ---\n")
    
    # 1. Load movie reviews
    with open('../datasets/movie_reviews.txt', 'r', encoding='utf-8') as f:
        reviews = [line.strip() for line in f.readlines() if line.strip()]
        
    # 2. Assign labels (Positive=Positive sentiment, Negative=Negative sentiment)
    labels = ["Positive", "Negative", "Positive", "Negative", "Positive"]
    
    print("Input:")
    for rev, label in zip(reviews, labels):
        print(f"- {rev[:50]}... (Actual: {label})")
    print()
        
    # 3. Preprocess text
    processed_reviews = [preprocess_text(r) for r in reviews]
    print("Processed Data:")
    print(f"Preview: {processed_reviews[0][:50]}...\n")
    
    # 4. Convert text to numerical features and Train Naive Bayes
    model = make_pipeline(CountVectorizer(), MultinomialNB())
    model.fit(processed_reviews, labels)
    
    # 5. Predict sentiment
    predictions = model.predict(processed_reviews)
    
    # 6. Print Results
    print("Result:")
    for rev, pred in zip(reviews, predictions):
        print(f"Review: {rev}")
        print(f"Predicted Sentiment: {pred}\n")
        
    print("Explanation:")
    print("A Naive Bayes classifier was trained using word counts (CountVectorizer). It compares word frequencies in positive versus negative reviews, allowing it to predict the sentiment of each text based on the learned word patterns.")

if __name__ == "__main__":
    main()
