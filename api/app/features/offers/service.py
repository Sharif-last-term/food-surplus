from psycopg import Connection

from app.features.accounts.models import Account
from app.features.offers.models import Offer, OfferInput


def create(db: Connection, donor: Account, offer: OfferInput) -> Offer:
    raise NotImplementedError("P06")


def find(db: Connection, account: Account, offer_id: int) -> Offer:
    """Raise NotFound when the offer is missing or the account may not see it."""
    raise NotImplementedError("P06")


def visible_to(db: Connection, account: Account) -> list[Offer]:
    """Donors see their own offers, reviewers the pending queue, coordinators the eligible offers."""
    raise NotImplementedError("P06")
