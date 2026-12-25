from fastapi import APIRouter, Response

from app.database import Database
from app.features.accounts import service
from app.features.accounts.access import SESSION_COOKIE, SignedIn
from app.features.accounts.models import Account, SignIn

router = APIRouter(tags=["accounts"])


@router.post("/sessions", status_code=201)
def sign_in(credentials: SignIn, response: Response, db: Database) -> Account:
    account, token = service.sign_in(db, credentials)
    response.set_cookie(SESSION_COOKIE, token, httponly=True, secure=True, samesite="lax")
    return account


@router.get("/me")
def me(account: SignedIn) -> Account:
    return account
