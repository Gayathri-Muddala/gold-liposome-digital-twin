"""Make predictions with a trained model."""
from pathlib import Path
import joblib
import pandas as pd


def predict(input_values: dict, model_path: str = "models/formulation_model.joblib") -> dict:
    bundle = joblib.load(Path(model_path))
    features, targets = bundle["features"], bundle["targets"]
    missing = sorted(set(features) - set(input_values))
    if missing:
        raise ValueError(f"Missing input parameters: {missing}")
    row = pd.DataFrame([{name: float(input_values[name]) for name in features}], columns=features)
    values = bundle["model"].predict(row)[0]
    return {target: float(value) for target, value in zip(targets, values)}
