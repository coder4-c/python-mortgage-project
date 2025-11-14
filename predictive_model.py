import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

def train_prepayment_model(merged: pd.DataFrame, model_path: str = "Outputs/prepayment_model.pkl"):
    """
    Train a random forest model to predict prepayment type using loan and yield features.
    """
    # Select features
    features = [
        'CurrentActualUPB', 'CurrentInterestRate', 'EstimatedLTV', 'LoanAge',
        'NPV', '2y_rate', '10y_rate', '30y_rate', '10y_2y_spread'
    ]
    
    # Drop rows with missing values
    data = merged[features + ['PrepayType']].dropna()
    
    X = data[features]
    y = data['PrepayType']
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    # Train model
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    
    # Evaluate
    y_pred = model.predict(X_test)
    report = classification_report(y_test, y_pred)
    print("Model Performance:\n", report)
    
    # Save model
    joblib.dump(model, model_path)
    
    return model, report

# To be called in main script after merging features