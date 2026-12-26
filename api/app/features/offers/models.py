from typing import Literal

from pydantic import AwareDatetime, BaseModel

from app.fields import Portions, Text


class OfferInput(BaseModel):
    food_type: Text
    portions: Portions
    prepared_at: AwareDatetime
    pickup_deadline: AwareDatetime
    storage: Text
    location: Text


class Offer(OfferInput):
    id: int
    review_state: Literal["pending", "approved", "rejected"]
    remaining_portions: int
