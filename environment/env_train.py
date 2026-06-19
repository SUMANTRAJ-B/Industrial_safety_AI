import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("dataset_v2.csv")

X = df[[
    "gas",
    "flame",
    "temp",
    "humidity",
    "dust"
]]
y = df["status"]

env_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

env_model.fit(X, y)

joblib.dump(env_model, "environment_rf.pkl")

print("Model trained successfully!")