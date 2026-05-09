# Date: 09-03-2026
# Assignment Name: House Price Predictor

import os
import pandas as pd
try:
    from sklearn.linear_model import LinearRegression
    from sklearn.model_selection import train_test_split
    from sklearn.metrics import mean_absolute_error
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

def predict_house_prices():
    """
    Trains a Linear Regression model to predict house prices based on features.
    """
    print("--- House Price Predictor Model ---")
    
    # Step 1: Resolve dataset path relatively
    script_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_path = os.path.join(script_dir, "..", "house_price_data.csv")
    
    if not os.path.exists(dataset_path):
        print("House price dataset not found.")
        return
        
    df = pd.read_csv(dataset_path)
    print("Dataset Loaded Successfully.")
    
    if not HAS_SKLEARN:
        print("scikit-learn is not available for model training.")
        return
        
    # Step 2: Separate Features (X) and Target (y)
    X = df[['Area', 'Bedrooms', 'Age']]
    y = df['Price']
    
    # Step 3: Train-Test Split (80% Train, 20% Test)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    # Step 4: Initialize and Train the Linear Regression Model
    model = LinearRegression()
    model.fit(X_train, y_train)
    print("Model Training Complete.")
    
    # Step 5: Make predictions on test set
    predictions = model.predict(X_test)
    
    # Step 6: Evaluate Model
    mae = mean_absolute_error(y_test, predictions)
    print(f"\nModel Evaluation:")
    print(f"Mean Absolute Error (MAE): ${mae:.2f}")
    
    print("\nSample Output (Actual vs Predicted):")
    for actual, pred in zip(y_test[:3], predictions[:3]):
        print(f"Actual: ${actual} | Predicted: ${pred:.2f}")

if __name__ == "__main__":
    predict_house_prices()
