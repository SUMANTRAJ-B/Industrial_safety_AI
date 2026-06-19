import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# =====================================
# LOAD DATASET
# =====================================

df = pd.read_csv("dataset_v2.csv")

X = df[
    [
        "gas",
        "flame",
        "temp",
        "humidity",
        "dust"
    ]
]

y = df["status"]

# =====================================
# SAME SPLIT USED DURING TRAINING
# =====================================

X_train, X_test, y_train, y_test = (
    train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )
)

# =====================================
# LOAD MODEL
# =====================================

model = joblib.load(
    "environment_rf.pkl"
)

# =====================================
# PREDICTIONS
# =====================================

y_pred = model.predict(X_test)

# =====================================
# METRICS
# =====================================

print("\n================================")
print("MODEL EVALUATION")
print("================================")

print(
    f"Accuracy : {accuracy_score(y_test,y_pred)*100:.2f}%"
)

print(
    f"Precision: {precision_score(y_test,y_pred,average='weighted')*100:.2f}%"
)

print(
    f"Recall   : {recall_score(y_test,y_pred,average='weighted')*100:.2f}%"
)

print(
    f"F1 Score : {f1_score(y_test,y_pred,average='weighted')*100:.2f}%"
)

# =====================================
# CLASSIFICATION REPORT
# =====================================

print("\n================================")
print("CLASSIFICATION REPORT")
print("================================")

print(
    classification_report(
        y_test,
        y_pred
    )
)

# =====================================
# CONFUSION MATRIX
# =====================================

print("\n================================")
print("CONFUSION MATRIX")
print("================================")

print(
    confusion_matrix(
        y_test,
        y_pred
    )
)

# =====================================
# FEATURE IMPORTANCE
# =====================================

print("\n================================")
print("FEATURE IMPORTANCE")
print("================================")

features = [
    "gas",
    "flame",
    "temp",
    "humidity",
    "dust"
]

for feature, importance in zip(
    features,
    model.feature_importances_
):
    print(
        f"{feature:10s} : {importance:.4f}"
    )

# =====================================
# SAMPLE TESTS
# =====================================

print("\n================================")
print("SAMPLE TESTS")
print("================================")

tests = {

    "NORMAL":
    [[650,1,28.5,77,750]],

    "CAUTION_GAS":
    [[1000,1,28.5,77,750]],

    "DANGER_GAS":
    [[1400,1,28.5,77,750]],

    "CAUTION_DUST":
    [[650,1,28.5,77,1400]],

    "DANGER_DUST":
    [[650,1,28.5,77,2500]],

    "FIRE":
    [[650,0,28.5,77,750]]
}

for name,data in tests.items():

    pred = model.predict(data)[0]

    prob = max(
        model.predict_proba(data)[0]
    ) * 100

    print(
        f"{name:15s} -> "
        f"{pred:10s} "
        f"({prob:.2f}%)"
    )