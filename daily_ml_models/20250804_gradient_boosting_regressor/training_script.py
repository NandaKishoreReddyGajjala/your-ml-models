#!/usr/bin/env python3
"""
Training script for gradient_boosting_regressor
Generated on 2025-08-04
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, mean_squared_error
import joblib
import json

# Load data
data = pd.read_csv('training_data.csv')
X = data.drop('target', axis=1)
y = data['target']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Load model configuration
with open('model_info.json', 'r') as f:
    config = json.load(f)

# Initialize and train model
from sklearn.ensemble._gb import GradientBoostingRegressor
model = GradientBoostingRegressor(**config['params'])
model.fit(X_train, y_train)

# Evaluate
train_pred = model.predict(X_train)
test_pred = model.predict(X_test)

if config['task'] == 'classification':
    train_score = accuracy_score(y_train, train_pred)
    test_score = accuracy_score(y_test, test_pred)
    print(f"Training Accuracy: {train_score:.4f}")
    print(f"Test Accuracy: {test_score:.4f}")
else:
    train_score = mean_squared_error(y_train, train_pred)
    test_score = mean_squared_error(y_test, test_pred)
    print(f"Training MSE: {train_score:.4f}")
    print(f"Test MSE: {test_score:.4f}")

# Save model
joblib.dump(model, 'model.pkl')
print("Model saved as model.pkl")
