# Date: 02-03-2026
# Assignment Name: ML Idea Generator

import random

def generate_ml_idea():
    """
    Generates a random machine learning project idea.
    Combines a domain, an algorithm, and a data type.
    """
    print("--- ML Idea Generator ---")
    
    # Step 1: Define possible project components
    domains = ["Healthcare", "Finance", "Sports", "Retail", "Education", "AgriTech"]
    algorithms = ["Random Forest", "Neural Networks", "K-Means Clustering", "Support Vector Machines", "XGBoost"]
    data_types = ["Time-series data", "Image data", "Textual data", "Tabular data", "Audio data"]
    task_types = ["Classification", "Regression", "Anomaly Detection", "Pattern Recognition", "Recommendation"]
    
    # Step 2: Randomly select one from each category
    selected_domain = random.choice(domains)
    selected_algo = random.choice(algorithms)
    selected_data = random.choice(data_types)
    selected_task = random.choice(task_types)
    
    # Step 3: Print structured idea
    print("\n💡 Your Next Machine Learning Project Idea:")
    print("=" * 45)
    print(f"Domain: {selected_domain}")
    print(f"Task: {selected_task}")
    print(f"Algorithm: {selected_algo}")
    print(f"Data Source: {selected_data}")
    print("=" * 45)
    print(f"Concept: Build a {selected_task.lower()} pipeline using {selected_algo} to analyze {selected_data.lower()} in the {selected_domain} industry.")

if __name__ == "__main__":
    generate_ml_idea()
