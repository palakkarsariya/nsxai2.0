import os
import numpy as np
import joblib
from tensorflow import keras

MODEL_PATH = os.path.join(os.path.dirname(__file__), "assets", "heart_disease_rebuilt.keras")
MODEL = keras.models.load_model(MODEL_PATH)

SCALER_PATH = os.path.join(os.path.dirname(__file__), "assets", "scaler.pkl")
SCALER = joblib.load(SCALER_PATH) if os.path.exists(SCALER_PATH) else None

FEATURE_ORDER = [
    "age","sex","cp","trestbps","chol","fbs","restecg",
    "thalach","exang","oldpeak","slope","ca","thal"
]

def preprocess(patient):
    x = np.array([float(getattr(patient, f)) for f in FEATURE_ORDER]).reshape(1, -1)
    if SCALER:
        x = SCALER.transform(x)
    return x

def predict(patient):
    x = preprocess(patient)
    y_pred = MODEL.predict(x)
    prob = float(y_pred[0][0]) if y_pred.shape[1] == 1 else float(y_pred[0][1])
    label = "Heart Disease Present" if prob >= 0.5 else "Heart Disease Absent"
    return label, prob