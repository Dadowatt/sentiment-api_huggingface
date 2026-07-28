import os
from dotenv import load_dotenv
from transformers import pipeline

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")


# ==========================
# Modèle de sentiment
# ==========================

SENTIMENT_MODEL = "cardiffnlp/twitter-xlm-roberta-base-sentiment-multilingual"
SENTIMENT_REVISION = "82107f4ccba672c9ab1eee538e727e462cad21de"

sentiment_classifier = pipeline(
    "sentiment-analysis",
    model=SENTIMENT_MODEL,
    revision=SENTIMENT_REVISION,
    token=HF_TOKEN
)


# ==========================
# Modèle de détection urgence
# ==========================

URGENCY_MODEL = "MoritzLaurer/mDeBERTa-v3-base-mnli-xnli"
URGENCY_REVISION = "8adb042d524ecd5c26d3e3ba0e3fbcf7e2d0864c"

urgency_classifier = pipeline(
    "zero-shot-classification",
    model=URGENCY_MODEL,
    revision=URGENCY_REVISION,
    token=HF_TOKEN
)


# ==========================
# Analyse sentiment
# ==========================

def predict_sentiment(text: str):

    result = sentiment_classifier(text)

    return result[0]


# ==========================
# Détection urgence
# ==========================

def detect_urgency(text: str) -> bool:

    result = urgency_classifier(
        text,
        candidate_labels=[
            "urgent"
        ]
    )

    score = result["scores"][0]

    return score > 0.7