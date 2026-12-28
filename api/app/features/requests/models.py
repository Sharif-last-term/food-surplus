from typing import Self

from pydantic import AwareDatetime, BaseModel, computed_field, model_validator

from app.fields import Portions, Text


class FoodRequestInput(BaseModel):
    food_type: Text
    portions: Portions
    receive_from: AwareDatetime
    receive_until: AwareDatetime

    @model_validator(mode="after")
    def window_is_ordered(self) -> Self:
        if self.receive_until <= self.receive_from:
            raise ValueError("The receiving window must end after it starts")
        return self


class FoodRequest(FoodRequestInput):
    id: int
    outstanding_portions: int

    @computed_field
    @property
    def status(self) -> str:
        return "allocated" if self.outstanding_portions == 0 else "submitted"


class InstitutionProfile(BaseModel):
    address: Text
    contact: Text
