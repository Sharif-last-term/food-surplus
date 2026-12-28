"""Who is calling, and may they? Every protected route declares one of these."""

from typing import Annotated

from fastapi import Cookie, Depends

from app.database import Database
from app.errors import Forbidden, Unauthenticated
from app.features.accounts import service
from app.features.accounts.models import Account, Role

SESSION_COOKIE = "session"
SessionCookie = Annotated[str | None, Cookie(alias=SESSION_COOKIE)]


def session_token(session: SessionCookie = None) -> str:
    if not session:
        raise Unauthenticated("ابتدا وارد شوید.")
    return session


def current_account(token: Annotated[str, Depends(session_token)], db: Database) -> Account:
    return service.account_for_session(db, token)


SignedIn = Annotated[Account, Depends(current_account)]


def allow(*roles: Role):
    def check(account: SignedIn) -> Account:
        if account.role not in roles:
            raise Forbidden("نقش شما اجازه این کار را ندارد.")
        return account

    return Depends(check)
