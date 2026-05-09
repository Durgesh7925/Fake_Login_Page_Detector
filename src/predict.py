import joblib
import os
from src.feature_extraction import extract_features

# current file ka folder path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# model ka correct path
MODEL_PATH = os.path.join(BASE_DIR, "model", "phishing_model.pkl")

# model load
model = joblib.load(MODEL_PATH)

def predict_url(url):
    features = extract_features(url)
    result = model.predict([features])

    if result[0] == 1:
        return "⚠ PHISHING WEBSITE"
    else:
        return "✅ LEGIT WEBSITE"
