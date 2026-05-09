# Date: 11-03-2026
# Assignment Name: Customer Segmentation with KMeans

import os
import pandas as pd
try:
    from sklearn.cluster import KMeans
    from sklearn.preprocessing import StandardScaler
    import matplotlib.pyplot as plt
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

def kmeans_segmentation():
    """
    Performs K-Means clustering on mall customer Data to identify distinct segments.
    """
    print("--- Customer Segmentation using K-Means ---")
    
    # Step 1: Load dataset
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, "..", "mall_customers.csv")
    
    if not os.path.exists(dataset_path):
        print("Dataset mall_customers.csv not found.")
        return
        
    df = pd.read_csv(dataset_path)
    
    if not HAS_SKLEARN:
        print("scikit-learn is missing. Cannot perform clustering.")
        return
        
    print("Dataset Loaded. Analyzing features 'Annual_Income' and 'Spending_Score'...")
    
    # Step 2: Feature Selection and Scaling
    X = df[['Annual_Income', 'Spending_Score']]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    # Step 3: KMeans Training
    num_clusters = 3
    print(f"Applying KMeans with {num_clusters} clusters...")
    kmeans = KMeans(n_clusters=num_clusters, random_state=42, n_init=10)
    
    # Step 4: Fit and Predict
    clusters = kmeans.fit_predict(X_scaled)
    df['Cluster'] = clusters
    
    # Step 5: Report Results
    print("\n[Segmentation Results]")
    for cluster_id in range(num_clusters):
        cluster_data = df[df['Cluster'] == cluster_id]
        print(f"\n--- Cluster {cluster_id} ---")
        print(f"Number of Customers: {len(cluster_data)}")
        print(f"Average Income: {cluster_data['Annual_Income'].mean():.2f}")
        print(f"Average Spending Score: {cluster_data['Spending_Score'].mean():.2f}")
        
    print("\nSegmentation complete. The data points have been grouped into meaningful clusters.")

if __name__ == "__main__":
    kmeans_segmentation()
