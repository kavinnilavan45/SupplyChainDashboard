
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    f1_score,
    fbeta_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler


# =========================================================
# 1. PROJECT PATHS
# =========================================================

PROJECT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = PROJECT_DIR / "data" / "processed" / "orders_prepared.csv"
MODEL_DIR = PROJECT_DIR / "models"
REPORT_DIR = PROJECT_DIR / "reports"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
REPORT_DIR.mkdir(parents=True, exist_ok=True)


# =========================================================
# 2. LOAD AND SORT DATA
# =========================================================

print("\nLoading prepared order data...")

df = pd.read_csv(DATA_PATH)

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

df = df.dropna(
    subset=["Order_Date", "Actual_Delay"]
)

df = df.sort_values(
    "Order_Date"
).reset_index(drop=True)

print("Total orders:", len(df))
print("Date range:", df["Order_Date"].min(), "to", df["Order_Date"].max())


# =========================================================
# 3. DEFINE FEATURES AND TARGET
# =========================================================

target_column = "Actual_Delay"

numeric_features = [
    "Order_Month",
    "Order_Weekday",
    "Scheduled_Days",
    "Number_of_Items",
    "Number_of_Products",
    "Number_of_Categories",
    "Total_Quantity",
    "Average_Product_Price",
    "Average_Discount",
    "Total_Discount",
    "Average_Discount_Rate",
]

categorical_features = [
    "Shipping_Mode",
    "Payment_Type",
    "Customer_Segment",
    "Market",
    "Order_Region",
    "Order_Country",
]

feature_columns = numeric_features + categorical_features

X = df[feature_columns].copy()
y = df[target_column].astype(int).copy()


# =========================================================
# 4. CHRONOLOGICAL DATA SPLIT
# =========================================================

total_rows = len(df)

train_end = int(total_rows * 0.70)
validation_end = int(total_rows * 0.80)

X_train = X.iloc[:train_end]
y_train = y.iloc[:train_end]

X_validation = X.iloc[train_end:validation_end]
y_validation = y.iloc[train_end:validation_end]

X_test = X.iloc[validation_end:]
y_test = y.iloc[validation_end:]

print("\nDATA SPLIT")
print("-" * 50)

print("Training orders:", len(X_train))
print("Validation orders:", len(X_validation))
print("Test orders:", len(X_test))

print("\nDate boundaries:")

print(
    "Training:",
    df.iloc[0]["Order_Date"],
    "to",
    df.iloc[train_end - 1]["Order_Date"],
)

print(
    "Validation:",
    df.iloc[train_end]["Order_Date"],
    "to",
    df.iloc[validation_end - 1]["Order_Date"],
)

print(
    "Testing:",
    df.iloc[validation_end]["Order_Date"],
    "to",
    df.iloc[-1]["Order_Date"],
)


# =========================================================
# 5. PREPROCESSING FUNCTION
# =========================================================

def create_preprocessor(scale_numeric=False):

    if scale_numeric:

        numeric_pipeline = Pipeline(
            steps=[
                (
                    "imputer",
                    SimpleImputer(strategy="median")
                ),
                (
                    "scaler",
                    StandardScaler()
                ),
            ]
        )

    else:

        numeric_pipeline = Pipeline(
            steps=[
                (
                    "imputer",
                    SimpleImputer(strategy="median")
                ),
            ]
        )

    categorical_pipeline = Pipeline(
        steps=[
            (
                "imputer",
                SimpleImputer(strategy="most_frequent")
            ),
            (
                "onehot",
                OneHotEncoder(
                    handle_unknown="ignore"
                )
            ),
        ]
    )

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "numeric",
                numeric_pipeline,
                numeric_features
            ),
            (
                "categorical",
                categorical_pipeline,
                categorical_features
            ),
        ]
    )

    return preprocessor


# =========================================================
# 6. DEFINE MACHINE LEARNING MODELS
# =========================================================

models = {

    "Logistic Regression": Pipeline(
        steps=[
            (
                "preprocessor",
                create_preprocessor(scale_numeric=True)
            ),
            (
                "classifier",
                LogisticRegression(
                    max_iter=2000,
                    class_weight="balanced",
                    random_state=42,
                )
            ),
        ]
    ),

    "Random Forest": Pipeline(
        steps=[
            (
                "preprocessor",
                create_preprocessor(scale_numeric=False)
            ),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=300,
                    max_depth=20,
                    min_samples_leaf=2,
                    class_weight="balanced",
                    random_state=42,
                    n_jobs=-1,
                )
            ),
        ]
    ),

}


# =========================================================
# 7. VALIDATION THRESHOLD SELECTION
# =========================================================

# Only validation data is used to select the threshold.
# We require at least 80% precision to avoid excessive
# false delay warnings.

MINIMUM_PRECISION = 0.80

threshold_candidates = np.round(
    np.arange(0.20, 0.81, 0.02),
    2
)

validation_results = []
threshold_results = []
trained_models = {}

print("\nMODEL TRAINING AND VALIDATION")
print("=" * 60)

for model_name, model in models.items():

    print("\nTraining:", model_name)

    # Train on training data only
    model.fit(
        X_train,
        y_train
    )

    # Calculate validation probabilities
    validation_probabilities = model.predict_proba(
        X_validation
    )[:, 1]

    trained_models[model_name] = model

    model_threshold_results = []

    # Test candidate thresholds on validation data
    for threshold in threshold_candidates:

        validation_predictions = (
            validation_probabilities >= threshold
        ).astype(int)

        precision = precision_score(
            y_validation,
            validation_predictions,
            zero_division=0
        )

        recall = recall_score(
            y_validation,
            validation_predictions,
            zero_division=0
        )

        f1 = f1_score(
            y_validation,
            validation_predictions,
            zero_division=0
        )

        f2 = fbeta_score(
            y_validation,
            validation_predictions,
            beta=2,
            zero_division=0
        )

        result = {
            "Model": model_name,
            "Threshold": float(threshold),
            "Precision": precision,
            "Recall": recall,
            "F1": f1,
            "F2": f2,
            "Predicted_Delayed": int(
                validation_predictions.sum()
            ),
        }

        model_threshold_results.append(result)
        threshold_results.append(result)

    threshold_df = pd.DataFrame(
        model_threshold_results
    )

    # Keep thresholds satisfying the precision requirement
    eligible_thresholds = threshold_df[
        threshold_df["Precision"] >= MINIMUM_PRECISION
    ].copy()

    if eligible_thresholds.empty:

        print(
            "No threshold achieved the minimum precision.",
            "Using 0.50 as the fallback threshold."
        )

        fallback_threshold = 0.50

        fallback_predictions = (
            validation_probabilities >= fallback_threshold
        ).astype(int)

        selected_precision = precision_score(
            y_validation,
            fallback_predictions,
            zero_division=0
        )

        selected_recall = recall_score(
            y_validation,
            fallback_predictions,
            zero_division=0
        )

        selected_f1 = f1_score(
            y_validation,
            fallback_predictions,
            zero_division=0
        )

        selected_f2 = fbeta_score(
            y_validation,
            fallback_predictions,
            beta=2,
            zero_division=0
        )

        best_result = {
            "Model": model_name,
            "Threshold": fallback_threshold,
            "Precision": selected_precision,
            "Recall": selected_recall,
            "F1": selected_f1,
            "F2": selected_f2,
            "Predicted_Delayed": int(
                fallback_predictions.sum()
            ),
        }

    else:

        # Choose the highest F2 among eligible thresholds.
        # Use recall and precision as tie-breakers.
        eligible_thresholds = eligible_thresholds.sort_values(
            by=["F2", "Recall", "Precision"],
            ascending=[False, False, False]
        )

        best_result = eligible_thresholds.iloc[0].to_dict()

    validation_results.append(best_result)

    print("\nBest validation result:")
    print("Threshold:", best_result["Threshold"])
    print("Precision:", round(best_result["Precision"], 4))
    print("Recall:", round(best_result["Recall"], 4))
    print("F1:", round(best_result["F1"], 4))
    print("F2:", round(best_result["F2"], 4))


# =========================================================
# 8. SELECT THE BEST MODEL
# =========================================================

validation_comparison = pd.DataFrame(
    validation_results
)

validation_comparison = validation_comparison.sort_values(
    by=["F2", "Recall", "Precision"],
    ascending=[False, False, False]
).reset_index(drop=True)

validation_comparison.to_csv(
    REPORT_DIR / "validation_model_comparison.csv",
    index=False
)

# Save every validation threshold result
threshold_comparison = pd.DataFrame(
    threshold_results
)

threshold_comparison.to_csv(
    REPORT_DIR / "validation_threshold_comparison.csv",
    index=False
)

selected_row = validation_comparison.iloc[0]

selected_model_name = selected_row["Model"]

selected_threshold = float(
    selected_row["Threshold"]
)

selected_model = trained_models[
    selected_model_name
]

print("\nSELECTED MODEL")
print("=" * 50)

print("Model:", selected_model_name)
print("Threshold:", selected_threshold)
print("Validation F2:", round(selected_row["F2"], 4))


# =========================================================
# 9. FINAL TEST EVALUATION
# =========================================================

# The test data is used only after model and threshold
# selection. Do not use it to tune the model.

print("\nFINAL TEST EVALUATION")
print("=" * 60)

test_probabilities = selected_model.predict_proba(
    X_test
)[:, 1]

test_predictions = (
    test_probabilities >= selected_threshold
).astype(int)

test_accuracy = accuracy_score(
    y_test,
    test_predictions
)

test_precision = precision_score(
    y_test,
    test_predictions,
    zero_division=0
)

test_recall = recall_score(
    y_test,
    test_predictions,
    zero_division=0
)

test_f1 = f1_score(
    y_test,
    test_predictions,
    zero_division=0
)

test_f2 = fbeta_score(
    y_test,
    test_predictions,
    beta=2,
    zero_division=0
)

test_roc_auc = roc_auc_score(
    y_test,
    test_probabilities
)

test_cm = confusion_matrix(
    y_test,
    test_predictions
)

print("Selected model:", selected_model_name)
print("Threshold:", selected_threshold)

print("\nPerformance metrics:")
print("Accuracy:", round(test_accuracy, 4))
print("Precision:", round(test_precision, 4))
print("Recall:", round(test_recall, 4))
print("F1 score:", round(test_f1, 4))
print("F2 score:", round(test_f2, 4))
print("ROC-AUC:", round(test_roc_auc, 4))

print("\nConfusion Matrix:")
print(test_cm)

print("\nClassification Report:")

print(
    classification_report(
        y_test,
        test_predictions,
        target_names=["On Time", "Delayed"],
        zero_division=0
    )
)


# =========================================================
# 10. SAVE MODEL BUNDLE
# =========================================================

model_bundle = {
    "model": selected_model,
    "threshold": selected_threshold,
    "selected_model": selected_model_name,
    "features": feature_columns,
    "numeric_features": numeric_features,
    "categorical_features": categorical_features,
    "target": target_column,
    "minimum_precision": MINIMUM_PRECISION,
}

bundle_path = (
    MODEL_DIR / "delay_prediction_bundle.joblib"
)

joblib.dump(
    model_bundle,
    bundle_path
)


# =========================================================
# 11. SAVE FINAL TEST METRICS
# =========================================================

final_metrics = {
    "Selected_Model": selected_model_name,
    "Threshold": selected_threshold,
    "Minimum_Validation_Precision": MINIMUM_PRECISION,
    "Accuracy": test_accuracy,
    "Precision": test_precision,
    "Recall": test_recall,
    "F1": test_f1,
    "F2": test_f2,
    "ROC_AUC": test_roc_auc,
    "Test_Orders": len(X_test),
}

pd.DataFrame(
    [final_metrics]
).to_csv(
    REPORT_DIR / "final_model_evaluation.csv",
    index=False
)


# =========================================================
# 12. SAVE MODEL METADATA
# =========================================================

metadata = {
    "selected_model": selected_model_name,
    "threshold": selected_threshold,
    "target": target_column,
    "features": feature_columns,
    "split_method": "Chronological",
    "training_percentage": 70,
    "validation_percentage": 10,
    "test_percentage": 20,
    "minimum_validation_precision": MINIMUM_PRECISION,
    "validation_metrics": {
        "precision": float(selected_row["Precision"]),
        "recall": float(selected_row["Recall"]),
        "f1": float(selected_row["F1"]),
        "f2": float(selected_row["F2"]),
    },
    "test_metrics": {
        "accuracy": float(test_accuracy),
        "precision": float(test_precision),
        "recall": float(test_recall),
        "f1": float(test_f1),
        "f2": float(test_f2),
        "roc_auc": float(test_roc_auc),
    },
}

with open(
    MODEL_DIR / "model_metadata_v2.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        metadata,
        file,
        indent=4
    )


# =========================================================
# 13. COMPLETION MESSAGE
# =========================================================

print("\nSAVED FILES")
print("-" * 50)

print("Model bundle:", bundle_path)

print(
    "Validation comparison:",
    REPORT_DIR / "validation_model_comparison.csv"
)

print(
    "Threshold comparison:",
    REPORT_DIR / "validation_threshold_comparison.csv"
)

print(
    "Final evaluation:",
    REPORT_DIR / "final_model_evaluation.csv"
)

print(
    "Metadata:",
    MODEL_DIR / "model_metadata_v2.json"
)

print("\nMODEL TRAINING COMPLETED SUCCESSFULLY!")
