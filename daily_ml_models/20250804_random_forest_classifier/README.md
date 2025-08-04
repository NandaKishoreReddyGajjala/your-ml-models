# Random Forest Classifier

## Model Information
- **Date Created**: 2025-08-04
- **Algorithm**: Random Forest Classifier
- **Task Type**: Classification

## Dataset
**Dataset**: Wine (sklearn)\n**Samples**: 178\n**Features**: 13

## Model Parameters
```json
{
  "n_estimators": 179,
  "max_depth": 5,
  "min_samples_split": 4,
  "random_state": 42
}
```

## Performance Metrics
- **Training Accuracy**: 1.0000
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
