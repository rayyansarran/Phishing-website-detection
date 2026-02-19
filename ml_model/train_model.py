import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import os

# Generate a synthetic dataset for demonstration
# In a real scenario, we would load 'dataset.csv'
def generate_synthetic_dataset(n_samples=1000):
    np.random.seed(42)
    
    # 11 features as defined in feature_extraction.py
    # 0 = Safe, 1 = Phishing characteristic present
    
    # Generate "Safe" samples (mostly 0s)
    safe_data = np.random.choice([0, 1], size=(n_samples // 2, 11), p=[0.8, 0.2])
    safe_labels = np.zeros(n_samples // 2)
    
    # Generate "Phishing" samples (mostly 1s)
    phishing_data = np.random.choice([0, 1], size=(n_samples // 2, 11), p=[0.3, 0.7])
    phishing_labels = np.ones(n_samples // 2)
    
    X = np.vstack((safe_data, phishing_data))
    y = np.hstack((safe_labels, phishing_labels))
    
    return X, y

def train():
    print("Generating synthetic dataset...")
    X, y = generate_synthetic_dataset()
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    print("Training Random Forest Classifier...")
    clf = RandomForestClassifier(n_estimators=100, random_state=42)
    clf.fit(X_train, y_train)
    
    # Evaluate
    y_pred = clf.predict(X_test)
    print("Model Accuracy:", accuracy_score(y_test, y_pred))
    print(classification_report(y_test, y_pred))
    
    # Save model
    model_path = os.path.join(os.path.dirname(__file__), 'phishing_model.pkl')
    joblib.dump(clf, model_path)
    print(f"Model saved to {model_path}")

if __name__ == "__main__":
    train()
