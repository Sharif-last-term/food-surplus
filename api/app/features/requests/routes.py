from typing import Annotated

from fastapi import APIRouter, Depends, Path, Response

from app.database import Database
from app.features.accounts.access import allow
from app.features.accounts.models import Account
from app.features.requests import service
from app.features.requests.models import FoodRequest, FoodRequestInput, InstitutionProfile


async def prevent_caching(response: Response) -> None:
    response.headers["Cache-Control"] = "no-store"


router = APIRouter(tags=["requests"], dependencies=[Depends(prevent_caching)])

Institution = Annotated[Account, allow("institution")]
Reader = Annotated[Account, allow("institution", "coordinator")]


@router.post("/requests", status_code=201)
def create(request: FoodRequestInput, institution: Institution, db: Database) -> FoodRequest:
    return service.create(db, institution, request)


@router.get("/requests")
def visible(account: Reader, db: Database) -> list[FoodRequest]:
    return service.visible_to(db, account)


@router.get("/requests/{request_id}")
def find(request_id: Annotated[int, Path(gt=0, le=2**63 - 1)], account: Reader, db: Database) -> FoodRequest:
    return service.find(db, account, request_id)


@router.get("/institution")
def profile(institution: Institution, db: Database) -> InstitutionProfile:
    return service.profile(db, institution)


@router.post("/institution")
def save_profile(profile: InstitutionProfile, institution: Institution, db: Database) -> InstitutionProfile:
    return service.save_profile(db, institution, profile)
