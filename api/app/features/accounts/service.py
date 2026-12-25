from psycopg import Connection

from app.features.accounts.models import Account, SignIn


def sign_in(db: Connection, credentials: SignIn) -> tuple[Account, str]:
    """Return the account and a new session token."""
    raise NotImplementedError("P05")


def account_for_session(db: Connection, token: str) -> Account:
    """Return the account that owns a valid session. Raise Unauthenticated otherwise."""
    raise NotImplementedError("P05")
