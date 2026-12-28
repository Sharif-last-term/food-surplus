from typing import Annotated

from fastapi import APIRouter, Depends, Request, Response

from app.database import Database
from app.errors import Forbidden
from app.features.accounts import service
from app.features.accounts.access import SESSION_COOKIE, SessionCookie, SignedIn, session_token
from app.features.accounts.models import Account, Registration, SignIn


async def check_browser_origin(request: Request) -> None:
    if request.method == "POST" and request.headers.get("sec-fetch-site") in {"cross-site", "same-site"}:
        raise Forbidden("این درخواست باید از همین وب‌سایت ارسال شود.")


router = APIRouter(tags=["accounts"], dependencies=[Depends(check_browser_origin)])


@router.post("/sessions", status_code=201)
def sign_in(credentials: SignIn, response: Response, db: Database, previous: SessionCookie = None) -> Account:
    account, token = service.sign_in(db, credentials)
    if previous:
        service.sign_out(db, previous)
    response.set_cookie(SESSION_COOKIE, token, httponly=True, secure=True, samesite="lax")
    return account


@router.get("/me")
def me(account: SignedIn, response: Response) -> Account:
    response.headers["Cache-Control"] = "no-store"
    return account


@router.post("/accounts", status_code=201)
def register(data: Registration, db: Database) -> Account:
    return service.register(db, data)


@router.post("/sign-out", status_code=204)
def sign_out(response: Response, db: Database, token: Annotated[str, Depends(session_token)]) -> None:
    service.sign_out(db, token)
    response.delete_cookie(SESSION_COOKIE, secure=True, httponly=True, samesite="lax")
