from pydantic import BaseModel

from app.fields import Portions


class AllocationInput(BaseModel):
    offer_id: int
    request_id: int
    portions: Portions


class Allocation(AllocationInput):
    id: int
    remaining_portions: int
    outstanding_portions: int
