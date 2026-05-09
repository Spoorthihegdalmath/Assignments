# Date: 07-03-2026
# Assignment Name: KNN Recommendation

import os
import pandas as pd
try:
    from sklearn.neighbors import NearestNeighbors
    from sklearn.preprocessing import StandardScaler
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

def knn_recommendation_system():
    """
    Implements a K-Nearest Neighbors recommendation system using mall customers dataset.
    Given a customer's Age and Annual Income, it finds the most similar customers.
    """
    print("--- KNN Recommendation System ---")
    
    # Step 1: Load the mall customers dataset
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, "..", "mall_customers.csv")
    
    if not os.path.exists(dataset_path):
        print("Dataset mall_customers.csv not found.")
        return
        
    df = pd.read_csv(dataset_path)
    
    if not HAS_SKLEARN:
        print("scikit-learn not found. Skipping model training.")
        return
        
    # Step 2: Select features for recommendation
    # Typically, we can use Age and Annual_Income to find similar profiles
    features = ['Age', 'Annual_Income', 'Spending_Score']
    X = df[features]
    
    # Step 3: Scale the features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Step 4: Fit the KNN algorithm
    knn = NearestNeighbors(n_neighbors=3, algorithm='auto')
    knn.fit(X_scaled)
    
    # Step 5: Test Recommendation
    # Let's say we have a target customer profile (Age: 30, Income: 20k, Score: 50)
    target_customer = [[30, 20, 50]]
    target_scaled = scaler.transform(target_customer)
    
    distances, indices = knn.kneighbors(target_scaled)
    
    print(f"\nTarget Customer Profile: Age=30, Income=20k, Spending_Score=50")
    print("\n[Top 3 Recommended/Similar Customers from Database]")
    # Step 6: Display the nearest neighbors
    for i, idx in enumerate(indices[0]):
        print(f"\nNeighbor #{i+1} (Distance: {distances[0][i]:.2f}):")
        print(df.iloc[idx][['CustomerID', 'Gender', 'Age', 'Annual_Income', 'Spending_Score']])

if __name__ == "__main__":
    knn_recommendation_system()
