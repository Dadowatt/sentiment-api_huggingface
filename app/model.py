import os
from dotenv import load_dotenv
from transformers import pipeline

load_dotenv()

MODEL_NAME = "ac0hik/Sentiment_Analysis_French"
HF_TOKEN = os.getenv("HF_TOKEN")


classifier = pipeline(
    "sentiment-analysis",
    model=MODEL_NAME,
    token=HF_TOKEN
)


def predict_sentiment(text: str):
    result = classifier(text)

    return result[0]


URGENT_KEYWORDS = [
    "arnaque",
    "fraude",
    "escroquerie",
    "porter plainte",
    "plainte",
    "litige",
    "remboursement urgent",
    "avocat",
]


def detect_urgency(text: str) -> bool:
    text_lower = text.lower()

    for keyword in URGENT_KEYWORDS:
        if keyword in text_lower:
            return True

    return False