import os
from google import genai

# Initialize Gemini client with your API key
GEMINI_API_KEY = "AIzaSyDKfEZLEes-OxC4qaeqBps0bOZI1eqT4zw"
# AIzaSyDb4jXiQ4ATp8A8bxQVTvzR4J_aintF5RQ
client = genai.Client(api_key=GEMINI_API_KEY)

FEATURE_LABELS = {
    "age": "Age",
    "sex": "Sex",
    "cp": "Chest Pain Type",
    "trestbps": "Resting Blood Pressure",
    "chol": "Cholesterol",
    "fbs": "Fasting Blood Sugar",
    "restecg": "Resting ECG",
    "thalach": "Max Heart Rate",
    "exang": "Exercise Induced Angina",
    "oldpeak": "ST Depression",
    "slope": "Slope",
    "ca": "Major Vessels",
    "thal": "Thalassemia"
}

def explain(patient, label, prob):
    """Use Gemini AI (via google-genai) to generate a human-readable explanation."""
    features = {f: getattr(patient, f) for f in FEATURE_LABELS.keys()}

    prompt = (
        "You are a medical assistant. Given the following patient features and "
        "the neural network prediction, explain in simple terms why the model "
        "gave this result.\n\n"
        f"Prediction: {label} (probability {prob:.2f})\n\n"
        "Patient features:\n"
    )
    for key, value in features.items():
        prompt += f"- {FEATURE_LABELS[key]}: {value}\n"

    prompt += "\nProvide a clear, concise explanation highlighting the most relevant risk factors."

    # Call Gemini model (use supported model name from list())
    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    clean_text = response.text.replace("*", "")
    clean_text = clean_text.replace("#", "")
    return clean_text