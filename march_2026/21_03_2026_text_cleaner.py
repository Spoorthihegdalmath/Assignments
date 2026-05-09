# Date: 21-03-2026
# Assignment Name: Text Cleaner

import os
import re

def execute_text_cleaning_pipeline():
    """
    Reads messy sentences from a text dataset and applies an NLP cleaning pipeline.
    """
    print("--- Text Cleaner NLP Pipeline ---")
    
    # Step 1: Resolve dataset path
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, "..", "datasets", "messy_sentences.txt")
    
    if not os.path.exists(dataset_path):
        print(f"Dataset not found at: {dataset_path}")
        return
        
    try:
        # Step 2: Read raw text data
        with open(dataset_path, 'r', encoding='utf-8') as file:
            lines = file.readlines()
            
        print(f"Loaded {len(lines)} sentences for cleaning.\n")
        
        # Step 3: Text Cleaning Pipeline
        clean_lines = []
        for line in lines:
            # 3.1: Strip surrounding whitespace
            line = line.strip()
            # 3.2: Convert to lowercase
            line = line.lower()
            # 3.3: Remove special characters using regex (keep only alphabets, numbers, and spaces)
            line = re.sub(r'[^a-z0-9\s]', '', line)
            # 3.4: Collapse multiple spaces into a single space
            line = re.sub(r'\s+', ' ', line).strip()
            
            if line:
                clean_lines.append(line)
        
        # Step 4: Display sample results
        print("\n[Sample of Cleaned Sentences]")
        for c_line in clean_lines[:5]:
            print(f"-> {c_line}")
            
        print(f"\nSuccessfully cleaned and transformed base dataset.")
        
    except Exception as e:
        print(f"Error accessing dataset: {e}")

if __name__ == "__main__":
    execute_text_cleaning_pipeline()
