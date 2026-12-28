"""Train and evaluate baseline multi-output regression models."""
from pathlib import Path
import json
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from .data import FEATURES, TARGETS, load_dataset


def train_model(data_path: str, model_path: str = "models/formulation_model.joblib",
                metrics_path: str = "results/model_metrics.json", seed: int = 42) -> dict:
    df = load_dataset(data_path)
    if df["data_source"].nunique() != 1 or df["data_source"].iloc[0] != "simulated":
        print("NOTICE: dataset includes non-simulated records. Confirm provenance and split strategy.")
    X, y = df[FEATURES], df[TARGETS]
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=seed)
    model = RandomForestRegressor(n_estimators=400, min_samples_leaf=2,
                                  random_state=seed, n_jobs=-1)
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    metrics = {}
    for i, target in enumerate(TARGETS):
        metrics[target] = {
            "MAE": float(mean_absolute_error(y_test.iloc[:, i], pred[:, i])),
            "RMSE": float(mean_squared_error(y_test.iloc[:, i], pred[:, i]) ** 0.5),
            "R2": float(r2_score(y_test.iloc[:, i], pred[:, i])),
        }
    model_file, metrics_file = Path(model_path), Path(metrics_path)
    model_file.parent.mkdir(parents=True, exist_ok=True)
    metrics_file.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump({"model": model, "features": FEATURES, "targets": TARGETS,
                 "data_source": sorted(df["data_source"].unique())}, model_file)
    metrics_file.write_text(json.dumps(metrics, indent=2))
    return metrics


if __name__ == "__main__":
    print(json.dumps(train_model("data/synthetic/synthetic_formulation_data.csv"), indent=2))
