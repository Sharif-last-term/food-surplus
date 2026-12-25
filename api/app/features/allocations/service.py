from psycopg import Connection

from app.features.accounts.models import Account
from app.features.allocations.models import Allocation, AllocationInput


def allocate(db: Connection, coordinator: Account, allocation: AllocationInput) -> Allocation:
    """Lock the offer, then the request, then recheck balances, approval, food type and time.

    Raise NotFound for an unknown offer or request and Conflict when any recheck fails.
    """
    raise NotImplementedError("P09")
