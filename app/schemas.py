from pydantic import BaseModel, Field


class ReviewRequest(BaseModel):
    text: str = Field(
        min_length=3,
        max_length=5000
    )


class ReviewResponse(BaseModel):
    sentiment: str
    score: float
    is_urgent: bool