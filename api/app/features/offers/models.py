from typing import Literal, Self

from pydantic import AwareDatetime, BaseModel, model_validator

from app.fields import Portions, Text


class OfferInput(BaseModel):
    food_type: Text
    portions: Portions
    prepared_at: AwareDatetime
    pickup_deadline: AwareDatetime
    storage: Text
    location: Text

    @model_validator(mode="after")
    def deadline_follows_preparation(self) -> Self:
        if self.pickup_deadline <= self.prepared_at:
            raise ValueError("The pickup deadline must be after the preparation time")
        return self


class Offer(OfferInput):
    id: int
    review_state: Literal["pending", "approved", "rejected"]
    remaining_portions: int
