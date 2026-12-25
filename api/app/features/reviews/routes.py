from typing import Annotated

from fastapi import APIRouter

from app.database import Database
from app.features.accounts.access import allow
from app.features.accounts.models import Account
from app.features.reviews import service
from app.features.reviews.models import Review, ReviewInput

router = APIRouter(tags=["reviews"])

Reviewer = Annotated[Account, allow("reviewer")]


@router.post("/offers/{offer_id}/review", status_code=201)
def decide(offer_id: int, review: ReviewInput, reviewer: Reviewer, db: Database) -> Review:
    return service.decide(db, reviewer, offer_id, review)
