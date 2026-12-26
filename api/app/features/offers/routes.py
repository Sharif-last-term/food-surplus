from typing import Annotated

from fastapi import APIRouter

from app.database import Database
from app.features.accounts.access import allow
from app.features.accounts.models import Account
from app.features.offers import service
from app.features.offers.models import Offer, OfferInput

router = APIRouter(prefix="/offers", tags=["offers"])

Donor = Annotated[Account, allow("donor")]
Reader = Annotated[Account, allow("donor", "reviewer", "coordinator")]


@router.post("", status_code=201)
def create(offer: OfferInput, donor: Donor, db: Database) -> Offer:
    return service.create(db, donor, offer)


@router.get("")
def visible(account: Reader, db: Database) -> list[Offer]:
    return service.visible_to(db, account)


@router.get("/{offer_id}")
def find(offer_id: int, account: Reader, db: Database) -> Offer:
    return service.find(db, account, offer_id)
