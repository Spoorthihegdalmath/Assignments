# Date: 10-03-2026
# Assignment Name: Spam Classifier Design

import os
import pandas as pd
try:
    from sklearn.feature_extraction.text import CountVectorizer
    from sklearn.naive_bayes import MultinomialNB
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import accuracy_score, classification_report
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

def train_spam_classifier():
    """
    Trains a Naive Bayes classifier to detect spam or ham messages.
    """
    print("--- Spam Classifier Training ---")
    
    # Step 1: Load dataset
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, "..", "spam_messages.csv")
    
    if not os.path.exists(dataset_path):
        print("Spam dataset not found.")
        return
        
    df = pd.read_csv(dataset_path)
    
    if not HAS_SKLEARN:
        print("scikit-learn is missing. Ensure standard ML libraries are installed.")
        return
        
    # Step 2: Text Vectorization
    print("Vectorizing text data...")
    vectorizer = CountVectorizer(stop_words='english')
    X = vectorizer.fit_transform(df['Message'])
    y = df['Category']
    
    # Step 3: Train-Test Split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
    
    # Step 4: Initialize and Train Multinomial Naive Bayes model
    print("Training Multinomial Naive Bayes Model...")
    classifier = MultinomialNB()
    classifier.fit(X_train, y_train)
    
    # Step 5: Predictions and Report
    predictions = classifier.predict(X_test)
    acc = accuracy_score(y_test, predictions)
    print(f"\nModel Accuracy: {acc * 100:.2f}%")
    print("\nClassification Report:")
    print(classification_report(y_test, predictions, zero_division=0))
    
    # Step 6: Test Custom Mocks
    print("\nTesting Custom Data:")
    test_msgs = [
        "WINNER!! You have been selected for a cash prize. Reply to claim.",
        "Hey, are we still meeting for lunch tomorrow?"
    ]
    test_vecs = vectorizer.transform(test_msgs)
    test_preds = classifier.predict(test_vecs)
    
    for msg, pred in zip(test_msgs, test_preds):
        print(f"[{pred.upper()}] - {msg}")

if __name__ == "__main__":
    train_spam_classifier()
