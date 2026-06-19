import joblib

env_model = joblib.load("environment_rf.pkl")

sample = [[950,1,28.5,76.0,750]]

prediction = env_model.predict(sample)

print("Prediction:", prediction[0])