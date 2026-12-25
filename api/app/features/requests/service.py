from psycopg import Connection

from app.features.accounts.models import Account
from app.features.requests.models import FoodRequest, FoodRequestInput


def create(db: Connection, institution: Account, request: FoodRequestInput) -> FoodRequest:
    raise NotImplementedError("P07")


def find(db: Connection, account: Account, request_id: int) -> FoodRequest:
    """Raise NotFound when the request is missing or the account may not see it."""
    raise NotImplementedError("P07")


def visible_to(db: Connection, account: Account) -> list[FoodRequest]:
    """Institutions see their own requests, coordinators the open ones."""
    raise NotImplementedError("P07")
