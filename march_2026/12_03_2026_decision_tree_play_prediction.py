# Date: 12-03-2026
# Assignment Name: Decision Tree Play Prediction

import pandas as pd
try:
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.preprocessing import LabelEncoder
    HAS_SKLEARN = True
except ImportError:
    HAS_SKLEARN = False

def play_tennis_prediction():
    """
    Builds a Decision Tree Classifier using a dummy weather dataset to predict 'Play'.
    """
    print("--- Decision Tree Play Predictor ---")
    
    # Step 1: Create a mock dummy dataset
    data = {
        'Outlook': ['Sunny', 'Sunny', 'Overcast', 'Rain', 'Rain', 'Rain', 'Overcast', 'Sunny', 'Sunny', 'Rain', 'Sunny', 'Overcast', 'Overcast', 'Rain'],
        'Temp': ['Hot', 'Hot', 'Hot', 'Mild', 'Cool', 'Cool', 'Cool', 'Mild', 'Cool', 'Mild', 'Mild', 'Mild', 'Hot', 'Mild'],
        'Humidity': ['High', 'High', 'High', 'High', 'Normal', 'Normal', 'Normal', 'High', 'Normal', 'Normal', 'Normal', 'High', 'Normal', 'High'],
        'Wind': ['Weak', 'Strong', 'Weak', 'Weak', 'Weak', 'Strong', 'Strong', 'Weak', 'Weak', 'Weak', 'Strong', 'Strong', 'Weak', 'Strong'],
        'Play': ['No', 'No', 'Yes', 'Yes', 'Yes', 'No', 'Yes', 'No', 'Yes', 'Yes', 'Yes', 'Yes', 'Yes', 'No']
    }
    
    df = pd.DataFrame(data)
    print("Dataset Overview:")
    print(df.head())
    
    if not HAS_SKLEARN:
        print("\nscikit-learn is missing. Cannot train model.")
        return
        
    # Step 2: Encode categorical variables
    encoders = {}
    for column in df.columns:
        le = LabelEncoder()
        df[column] = le.fit_transform(df[column])
        encoders[column] = le
        
    # Step 3: Train-Test Separation
    X = df.drop('Play', axis=1)
    y = df['Play']
    
    # Step 4: Train Model
    print("\nTraining Decision Tree...")
    clf = DecisionTreeClassifier(criterion='entropy', random_state=42)
    clf.fit(X, y)
    
    # Step 5: Test Model with a new instance
    # Test instance (Outlook=Sunny, Temp=Cool, Humidity=Normal, Wind=Weak)
    # Mapping to encoded values
    try:
        test_instance = [[
            encoders['Outlook'].transform(['Sunny'])[0],
            encoders['Temp'].transform(['Cool'])[0],
            encoders['Humidity'].transform(['Normal'])[0],
            encoders['Wind'].transform(['Weak'])[0]
        ]]
        
        # Step 6: Prediction
        pred_encoded = clf.predict(test_instance)[0]
        pred_label = encoders['Play'].inverse_transform([pred_encoded])[0]
        print(f"\nPrediction for [Sunny, Cool, Normal, Weak]: {pred_label}")
    except Exception as e:
        print(f"Error making prediction: {e}")

if __name__ == "__main__":
    play_tennis_prediction()
