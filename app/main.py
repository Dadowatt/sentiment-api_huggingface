from fastapi import FastAPI, Request, HTTPException
from app.schemas import ReviewRequest, ReviewResponse
from app.model import predict_sentiment, detect_urgency
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

app = FastAPI()

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):

    errors = []

    for err in exc.errors():

        if err["type"] == "missing":
            message = "Ce champ est obligatoire."

        elif err["type"] == "string_too_short":
            message = "Le texte doit contenir au moins 3 caractères."

        elif err["type"] == "string_too_long":
            message = "Le texte est trop long."

        else:
            message = "Données invalides."

        errors.append({
            "champ": err["loc"][-1],
            "message": message
        })

    return JSONResponse(
        status_code=422,
        content={"errors": errors}
    )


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
            "score": round(prediction["score"], 1),
            "is_urgent": urgent
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )