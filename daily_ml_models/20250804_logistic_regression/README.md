# Logistic Regression

## Model Information
- **Date Created**: 2025-08-04
- **Algorithm**: Logistic Regression
- **Task Type**: Classification

## Dataset
**Dataset**: Synthetic classification dataset\n**Samples**: 972\n**Features**: 6

## Model Parameters
```json
{
  "C": 3.6481930191454994,
  "max_iter": 453,
  "random_state": 42
}
```

## Performance Metrics
- **Training Accuracy**: 0.9601
- **Validation Accuracy**: 0.9436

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
