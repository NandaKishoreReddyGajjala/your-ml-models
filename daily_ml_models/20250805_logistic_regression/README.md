# Logistic Regression

## Model Information
- **Date Created**: 2025-08-05
- **Algorithm**: Logistic Regression
- **Task Type**: Classification

## Dataset
**Dataset**: Iris (sklearn)\n**Samples**: 150\n**Features**: 4

## Model Parameters
```json
{
  "C": 0.5553679469137347,
  "max_iter": 883,
  "random_state": 42
}
```

## Performance Metrics
- **Training Accuracy**: 0.9667
- **Validation Accuracy**: 1.0000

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
