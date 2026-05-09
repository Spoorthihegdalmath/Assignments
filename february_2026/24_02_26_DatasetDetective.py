# Date: 24-02-2026
# Assignment Name: Dataset Detective

import os
import pandas as pd

def explore_data():
    """
    Loads a dataset and performs basic EDA (Exploratory Data Analysis).
    """
    print("--- Dataset Detective Data Profile ---")
    
    # Step 1: Resolve dataset path relatively
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, "..", "house_price_data.csv")
    
    if not os.path.exists(dataset_path):
        print(f"Dataset not found at: {dataset_path}")
        return
        
    try:
        # Step 2: Load the dataset
        df = pd.read_csv(dataset_path)
        print("Dataset successfully loaded!")
        
        # Step 3: Display basic information
        print("\n[Shape of Dataset]")
        print(f"Rows: {df.shape[0]} | Columns: {df.shape[1]}")
        
        print("\n[Column Data Types]")
        print(df.dtypes)
        
        print("\n[First 5 Rows Preview]")
        print(df.head())
        
        # Step 4: Simple Statistics
        print("\n[Data Description Summary]")
        print(df.describe())
        
    except Exception as e:
        print(f"Error exploring dataset: {e}")

if __name__ == "__main__":
    explore_data()
