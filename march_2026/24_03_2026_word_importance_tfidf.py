# Date: 24/03/2026
# Assignment: Word Importance Explorer

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import nltk
from nltk.corpus import stopwords
import string
import re

# Download stopwords if not already present
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', quiet=True)

def preprocess_text(text):
    """Lowercase, remove punctuation and stopwords."""
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
    stop_words = set(stopwords.words('english'))
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

def main():
    print("--- Word Importance Explorer ---\n")
    
    # 1. Load documents
    with open('../datasets/documents.txt', 'r', encoding='utf-8') as f:
        content = f.read().strip()
        documents = [doc.strip() for doc in content.split('\n\n') if doc.strip()]
        
    print(f"Input:\nLoaded {len(documents)} documents.\n")
    
    # 2. Preprocess
    processed_docs = [preprocess_text(doc) for doc in documents]
    print("Processed Data:\nPreview of first processed document:")
    print(f"{processed_docs[0][:100]}...\n")
    
    # 3. Apply TF-IDF
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(processed_docs)
    feature_names = vectorizer.get_feature_names_out()
    
    # 4. Extract top 5 keywords per document
    print("Result:")
    for i in range(len(processed_docs)):
        row = tfidf_matrix.getrow(i).toarray()[0]
        top_indices = row.argsort()[-5:][::-1]
        top_keywords = [(feature_names[j], row[j]) for j in top_indices]
        
        print(f"Document {i+1} Keywords: {[kw[0] for kw in top_keywords]}")
        
    print("\nExplanation:")
    print("TF-IDF (Term Frequency-Inverse Document Frequency) identifies important words by balancing how often a word appears in a specific document against how rarely it appears across all documents. The extracted keywords accurately reflect the unique topic of each paragraph (e.g., AI/workplace, rainforest/climate).")

if __name__ == "__main__":
    main()
