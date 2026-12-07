
import os
import logging
from pathlib import Path
from dotenv import load_dotenv
from google import genai

logger = logging.getLogger(__name__)

# Load environment variables from the project root
BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

# Get Gemini API key securely
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

client = (
    genai.Client(api_key=GEMINI_API_KEY)
    if GEMINI_API_KEY
    else None
)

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

    if client is None:
        logger.error("Gemini API key is missing.")
        return "AI explanation is currently unavailable."

    features = {
        field: getattr(patient, field)
        for field in FEATURE_LABELS
    }

    prompt = (
        "Explain this machine-learning heart disease prediction "
        "in simple English.\n\n"
        "This is a model prediction, not a confirmed medical diagnosis. "
        "Do not claim individual features caused the result. "
        "Do not recommend treatment.\n\n"
        f"Prediction: {label}\n"
        f"Model probability: {prob:.2f}\n\n"
        "Patient features:\n"
    )

    for key, value in features.items():
        prompt += f"- {FEATURE_LABELS[key]}: {value}\n"

    prompt += (
        "\nGive a short explanation of the prediction "
        "based on patterns learned by the model."
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        if not response.text:
            return "The AI service returned no explanation."

        return response.text.replace("*", "").replace("#", "").strip()

    except Exception:
        logger.exception("Gemini explanation generation failed.")
        return (
            "The prediction was generated, but the AI explanation "
            "is temporarily unavailable."
        )
