"""
Assignment Name : NLP Mini App
Date: 03/04/2026
Description : Build a chatbot, fake news detector, or keyword extractor.
"""

def extract_keywords(text):
    # Basic keyword extraction logic
    stop_words = set(['the', 'a', 'an', 'in', 'on', 'at', 'for', 'to', 'of', 'and', 'or', 'but', 'is', 'are', 'was', 'were'])
    words = text.lower().split()
    keywords = [word for word in words if word not in stop_words]
    return list(set(keywords))

if __name__ == "__main__":
    sample_text = "Natural language processing is a fascinating field of artificial intelligence."
    print("Original Text:", sample_text)
    print("Keywords:", extract_keywords(sample_text))
