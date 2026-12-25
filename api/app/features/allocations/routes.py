from typing import Annotated

from fastapi import APIRouter

from app.database import Database
from app.features.accounts.access import allow
from app.features.accounts.models import Account
from app.features.allocations import service
from app.features.allocations.models import Allocation, AllocationInput

router = APIRouter(prefix="/allocations", tags=["allocations"])

Coordinator = Annotated[Account, allow("coordinator")]


@router.post("", status_code=201)
def allocate(allocation: AllocationInput, coordinator: Coordinator, db: Database) -> Allocation:
    return service.allocate(db, coordinator, allocation)
