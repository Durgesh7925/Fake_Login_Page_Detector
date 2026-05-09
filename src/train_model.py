import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

# Dataset load
data = pd.read_csv("../dataset/phishing.csv")

# Input (X) aur Output (y)
X = data.drop("label", axis=1)
y = data["label"]

# Model banana
model = RandomForestClassifier()

# Model training
model.fit(X, y)

# Model save
joblib.dump(model, "../model/phishing_model.pkl")

print("Model trained and saved")
