# Date: 27/03/2026
# Assignment: Semantic Meaning 

import nltk
from nltk.corpus import wordnet

# Download wordnet if not already present
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet', quiet=True)
    
def get_similarity(word1, word2):
    synsets1 = wordnet.synsets(word1)
    synsets2 = wordnet.synsets(word2)
    
    if not synsets1 or not synsets2:
        return 0.0
        
    # Find max similarity between all synset pairs
    max_sim = 0
    for s1 in synsets1:
        for s2 in synsets2:
            sim = s1.wup_similarity(s2) # Wu-Palmer Similarity
            if sim and sim > max_sim:
                max_sim = sim
    return max_sim

def classify_relation(word1, word2, score):
    # Determine if words are opposite using antonyms
    synsets1 = wordnet.synsets(word1)
    antonyms = []
    for syn in synsets1:
        for lemma in syn.lemmas():
            if lemma.antonyms():
                antonyms.extend([ant.name() for ant in lemma.antonyms()])
                
    if word2 in antonyms:
        return "Opposite"
    elif score > 0.7:
        return "Similar"
    elif score > 0.3:
        return "Related"
    else:
        return "Unrelated"

def main():
    print("--- Semantic Meaning ---\n")
    
    # 1. Define word pairs
    word_pairs = [
        ("happy", "joyful"),
        ("hot", "cold"),
        ("car", "vehicle"),
        ("apple", "computer"),
        ("king", "queen")
    ]
    
    print("Input:")
    for w1, w2 in word_pairs:
        print(f"- ({w1}, {w2})")
    print()
    
    print("Processed Data:")
    print("Calculating Wu-Palmer similarity score and checking WordNet antonym relationships...\n")
    
    print("Result:")
    for w1, w2 in word_pairs:
        score = get_similarity(w1, w2)
        relation = classify_relation(w1, w2, score)
        print(f"Word Pair: {w1} - {w2}")
        print(f"Similarity Score: {score:.2f}")
        print(f"Relationship: {relation}\n")
        
    print("Explanation:")
    print("WordNet organizes words into sets of synonyms (synsets). We compute similarity using the Wu-Palmer metric (wup_similarity) based on the depth of the two synsets in the WordNet taxonomies. Antonyms are explicitly checked via WordNet lemmas.")

if __name__ == "__main__":
    main()
