from datetime import datetime
from typing import Literal, Self

from pydantic import BaseModel, model_validator

from app.fields import Text


class ReviewInput(BaseModel):
    decision: Literal["approved", "rejected"]
    reason: Text | None = None

    @model_validator(mode="after")
    def rejection_needs_reason(self) -> Self:
        if self.decision == "rejected" and self.reason is None:
            raise ValueError("Give a reason for the rejection")
        return self


class Review(BaseModel):
    offer_id: int
    reviewer_id: int
    decision: Literal["approved", "rejected"]
    reason: str | None
    decided_at: datetime
