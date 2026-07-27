from fastapi import FastAPI
from app.schemas import ReviewRequest, ReviewResponse
from app.model import predict_sentiment, detect_urgency

app = FastAPI()


@app.get("/")
def home():
    return {"message": "API sentiment opérationnelle"}


@app.post("/analyze-review", response_model=ReviewResponse)
def analyze_review(review: ReviewRequest):

    try:
        prediction = predict_sentiment(review.text)

        urgent = detect_urgency(review.text)

        return {
            "sentiment": prediction["label"],
            "is_urgent": urgent
        }

    except Exception:
        return {
            "sentiment": "unknown",
            "is_urgent": False
        }