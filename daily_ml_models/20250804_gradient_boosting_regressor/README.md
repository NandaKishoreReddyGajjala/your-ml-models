# Gradient Boosting Regressor

## Model Information
- **Date Created**: 2025-08-04
- **Algorithm**: Gradient Boosting Regressor
- **Task Type**: Regression

## Dataset
**Dataset**: Synthetic regression dataset\n**Samples**: 1107\n**Features**: 6

## Model Parameters
```json
{
  "n_estimators": 145,
  "learning_rate": 0.17764259817799816,
  "max_depth": 8,
  "random_state": 42
}
```

## Performance Metrics
- **Training Accuracy**: 1.0000
- **Validation Accuracy**: 0.8883

## Usage
```python
import joblib
import numpy as np

# Load the model
model = joblib.load('model.pkl')

# Make predictions
# predictions = model.predict(your_data)
```

## Files
- `model.pkl`: Trained model file
- `training_data.csv`: Dataset used for training
- `model_info.json`: Detailed model configuration
- `training_script.py`: Script used to train this model
