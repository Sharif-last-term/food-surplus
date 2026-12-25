from typing import Annotated

from fastapi import APIRouter

from app.database import Database
from app.features.accounts.access import allow
from app.features.accounts.models import Account
from app.features.requests import service
from app.features.requests.models import FoodRequest, FoodRequestInput

router = APIRouter(prefix="/requests", tags=["requests"])

Institution = Annotated[Account, allow("institution")]
Reader = Annotated[Account, allow("institution", "coordinator")]


@router.post("", status_code=201)
def create(request: FoodRequestInput, institution: Institution, db: Database) -> FoodRequest:
    return service.create(db, institution, request)


@router.get("")
def visible(account: Reader, db: Database) -> list[FoodRequest]:
    return service.visible_to(db, account)


@router.get("/{request_id}")
def find(request_id: int, account: Reader, db: Database) -> FoodRequest:
    return service.find(db, account, request_id)
