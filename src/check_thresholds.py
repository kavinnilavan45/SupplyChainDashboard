
from pathlib import Path

import joblib
import pandas as pd

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    fbeta_score,
    confusion_matrix,
)

PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_DIR / "data" / "processed" / "orders_prepared.csv"
MODEL_PATH = PROJECT_DIR / "models" / "delay_prediction_bundle.joblib"

# Load data
df = pd.read_csv(DATA_PATH)
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df = df.dropna(subset=["Order_Date", "Actual_Delay"])
df = df.sort_values("Order_Date").reset_index(drop=True)

# Load saved model bundle
bundle = joblib.load(MODEL_PATH)

model = bundle["model"]
features = bundle["features"]

# Recreate the same chronological test split
test_start = int(len(df) * 0.80)
test_df = df.iloc[test_start:].copy()

X_test = test_df[features]
y_test = test_df["Actual_Delay"].astype(int)

# Get probabilities
probabilities = model.predict_proba(X_test)[:, 1]

print("\nPREDICTED PROBABILITY SUMMARY")
print("-" * 45)

print(pd.Series(probabilities).describe())

print("\nACTUAL CLASS DISTRIBUTION")
print(y_test.value_counts(normalize=True))

# Evaluate different thresholds
thresholds = [
    0.10, 0.20, 0.30, 0.40, 0.45,
    0.50, 0.55, 0.60, 0.65, 0.70,
    0.75, 0.80, 0.85, 0.90
]

results = []

for threshold in thresholds:

    predictions = (probabilities >= threshold).astype(int)

    results.append({
        "Threshold": threshold,
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(
            y_test, predictions, zero_division=0
        ),
        "Recall": recall_score(
            y_test, predictions, zero_division=0
        ),
        "F1": f1_score(
            y_test, predictions, zero_division=0
        ),
        "F2": fbeta_score(
            y_test, predictions, beta=2, zero_division=0
        ),
        "Predicted_Delayed": int(predictions.sum()),
    })

results_df = pd.DataFrame(results)

print("\nTHRESHOLD COMPARISON")
print("-" * 90)
print(results_df.round(4).to_string(index=False))

print("\nCONFUSION MATRIX AT 0.50")
print(
    confusion_matrix(
        y_test,
        (probabilities >= 0.50).astype(int)
    )
)
