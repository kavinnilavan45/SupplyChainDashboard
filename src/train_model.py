
# ==========================================
# SUPPLY CHAIN LOGISTICS PROJECT
# STEP 5: MACHINE LEARNING MODEL TRAINING
# ==========================================

import json
import joblib
import pandas as pd

from pathlib import Path

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer

from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report,
    confusion_matrix
)

# 1. Set project paths
project_folder = Path(__file__).resolve().parent.parent

data_file = (
    project_folder
    / "data"
    / "processed"
    / "orders_prepared.csv"
)

model_folder = project_folder / "models"
report_folder = project_folder / "reports"

model_folder.mkdir(parents=True, exist_ok=True)
report_folder.mkdir(parents=True, exist_ok=True)

# 2. Load prepared order-level data
print("=" * 60)
print("SUPPLY CHAIN DELIVERY DELAY MODEL TRAINING")
print("=" * 60)

df = pd.read_csv(data_file)

df["Order_Date"] = pd.to_datetime(
    df["Order_Date"],
    errors="coerce"
)

df = df.dropna(subset=["Order_Date"]).copy()

print("\nDataset loaded successfully.")
print("Total orders:", len(df))

# 3. Define target and prediction features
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
    "Average_Discount_Rate"
]

categorical_features = [
    "Shipping_Mode",
    "Payment_Type",
    "Customer_Segment",
    "Market",
    "Order_Region",
    "Order_Country"
]

feature_columns = numeric_features + categorical_features

X = df[feature_columns]
y = df[target_column].astype(int)

# 4. Chronological train/test split
df = df.sort_values("Order_Date").reset_index(drop=True)

split_index = int(len(df) * 0.80)

train_df = df.iloc[:split_index]
test_df = df.iloc[split_index:]

X_train = train_df[feature_columns]
X_test = test_df[feature_columns]

y_train = train_df[target_column].astype(int)
y_test = test_df[target_column].astype(int)

print("\n4. TRAINING AND TESTING DATA")
print("Training orders:", len(X_train))
print("Testing orders:", len(X_test))

print(
    "Training date range:",
    train_df["Order_Date"].min(),
    "to",
    train_df["Order_Date"].max()
)

print(
    "Testing date range:",
    test_df["Order_Date"].min(),
    "to",
    test_df["Order_Date"].max()
)

# 5. Create preprocessing pipelines
numeric_preprocessor_lr = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler())
    ]
)

numeric_preprocessor_rf = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="median"))
    ]
)

categorical_preprocessor = Pipeline(
    steps=[
        ("imputer", SimpleImputer(strategy="most_frequent")),
        (
            "encoder",
            OneHotEncoder(handle_unknown="ignore")
        )
    ]
)

# Logistic Regression preprocessing
preprocessor_lr = ColumnTransformer(
    transformers=[
        ("numeric", numeric_preprocessor_lr, numeric_features),
        ("categorical", categorical_preprocessor, categorical_features)
    ]
)

# Random Forest preprocessing
preprocessor_rf = ColumnTransformer(
    transformers=[
        ("numeric", numeric_preprocessor_rf, numeric_features),
        ("categorical", categorical_preprocessor, categorical_features)
    ]
)

# 6. Define both machine-learning models
models = {
    "Logistic Regression": Pipeline(
        steps=[
            ("preprocessor", preprocessor_lr),
            (
                "classifier",
                LogisticRegression(
                    max_iter=2000,
                    class_weight="balanced",
                    random_state=42
                )
            )
        ]
    ),

    "Random Forest": Pipeline(
        steps=[
            ("preprocessor", preprocessor_rf),
            (
                "classifier",
                RandomForestClassifier(
                    n_estimators=300,
                    max_depth=20,
                    min_samples_leaf=2,
                    class_weight="balanced",
                    random_state=42,
                    n_jobs=-1
                )
            )
        ]
    )
}

# 7. Train and evaluate models
results = []
trained_models = {}

for model_name, model in models.items():

    print("\n" + "-" * 60)
    print("Training:", model_name)

    model.fit(X_train, y_train)

    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    accuracy = accuracy_score(y_test, predictions)
    precision = precision_score(
        y_test, predictions, zero_division=0
    )
    recall = recall_score(
        y_test, predictions, zero_division=0
    )
    f1 = f1_score(
        y_test, predictions, zero_division=0
    )
    roc_auc = roc_auc_score(y_test, probabilities)

    print("\nClassification Report:")
    print(
        classification_report(
            y_test,
            predictions,
            zero_division=0
        )
    )

    print("Confusion Matrix:")
    print(confusion_matrix(y_test, predictions))

    print("\nModel Metrics:")
    print("Accuracy :", round(accuracy, 4))
    print("Precision:", round(precision, 4))
    print("Recall   :", round(recall, 4))
    print("F1-score :", round(f1, 4))
    print("ROC-AUC  :", round(roc_auc, 4))

    results.append({
        "Model": model_name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1_Score": f1,
        "ROC_AUC": roc_auc
    })

    trained_models[model_name] = model

# 8. Compare models
results_df = pd.DataFrame(results)

results_df = results_df.sort_values(
    by="F1_Score",
    ascending=False
)

print("\n" + "=" * 60)
print("MODEL COMPARISON")
print("=" * 60)

print(results_df.round(4).to_string(index=False))

# 9. Select the model with the highest F1-score
best_model_name = results_df.iloc[0]["Model"]
best_model = trained_models[best_model_name]

print("\nSelected model:", best_model_name)

# 10. Save the selected model
model_path = model_folder / "best_delay_model.joblib"

joblib.dump(best_model, model_path)

# 11. Save model comparison report
results_path = report_folder / "model_comparison.csv"

results_df.to_csv(results_path, index=False)

# Save model metadata
metadata = {
    "selected_model": best_model_name,
    "target": target_column,
    "features": feature_columns,
    "training_orders": int(len(X_train)),
    "testing_orders": int(len(X_test)),
    "test_start_date": str(test_df["Order_Date"].min()),
    "test_end_date": str(test_df["Order_Date"].max())
}

with open(
    model_folder / "model_metadata.json",
    "w",
    encoding="utf-8"
) as file:
    json.dump(metadata, file, indent=4)

print("\nSaved model:", model_path)
print("Saved comparison:", results_path)

print("\n" + "=" * 60)
print("MODEL TRAINING COMPLETED")
print("=" * 60)
