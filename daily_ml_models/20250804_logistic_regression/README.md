# Logistic Regression

## Model Information
- **Date Created**: 2025-08-04
- **Algorithm**: Logistic Regression
- **Task Type**: Classification

## Dataset
**Dataset**: Synthetic classification dataset\n**Samples**: 1936\n**Features**: 20

## Model Parameters
```json
{
  "C": 5.0071663015094146,
  "max_iter": 797,
  "random_state": 42
}
```

## Performance Metrics
- **Training Accuracy**: 0.7410
- **Validation Accuracy**: 0.6959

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
