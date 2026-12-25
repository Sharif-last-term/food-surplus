from psycopg import Connection

from app.features.accounts.models import Account
from app.features.reviews.models import Review, ReviewInput


def decide(db: Connection, reviewer: Account, offer_id: int, review: ReviewInput) -> Review:
    """Raise NotFound for an unknown offer and Conflict when it already has a decision."""
    raise NotImplementedError("P08")
