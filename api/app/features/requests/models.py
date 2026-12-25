from pydantic import AwareDatetime, BaseModel

from app.fields import Portions, Text


class FoodRequestInput(BaseModel):
    food_type: Text
    portions: Portions
    receive_from: AwareDatetime
    receive_until: AwareDatetime


class FoodRequest(FoodRequestInput):
    id: int
    outstanding_portions: int
