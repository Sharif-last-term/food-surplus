import secrets
from hashlib import sha256

from psycopg import Connection

from app.errors import Conflict, Unauthenticated
from app.features.accounts.models import Account, Registration, SignIn
from app.features.accounts.rules import password_hash


def sign_in(db: Connection, credentials: SignIn) -> tuple[Account, str]:
    row = db.execute(
        """SELECT a.id, a.role, c.salt, c.password_hash
           FROM credentials c JOIN accounts a ON a.id=c.account_id WHERE c.email=%s""",
        (credentials.email,),
    ).fetchone()
    # Do the same expensive work for unknown addresses.
    digest = password_hash(credentials.password, row["salt"] if row else bytes(16))
    if not row or not secrets.compare_digest(digest, row["password_hash"]):
        raise Unauthenticated("ایمیل یا گذرواژه درست نیست.")
    token = secrets.token_urlsafe(32)
    db.execute("DELETE FROM sessions WHERE account_id=%s AND expires_at <= now()", (row["id"],))
    db.execute(
        """INSERT INTO sessions (token_hash, account_id, expires_at)
           VALUES (%s, %s, now() + interval '12 hours')""",
        (sha256(token.encode()).digest(), row["id"]),
    )
    return Account(id=row["id"], role=row["role"]), token


def account_for_session(db: Connection, token: str) -> Account:
    row = db.execute(
        """SELECT a.id, a.role FROM sessions s JOIN accounts a ON a.id=s.account_id
           WHERE s.token_hash=%s AND s.expires_at > now()""",
        (sha256(token.encode()).digest(),),
    ).fetchone()
    if not row:
        raise Unauthenticated("دوباره وارد شوید.")
    return Account(**row)


def sign_out(db: Connection, token: str) -> None:
    db.execute("DELETE FROM sessions WHERE token_hash=%s", (sha256(token.encode()).digest(),))


def register(db: Connection, data: Registration) -> Account:
    salt = secrets.token_bytes(16)
    digest = password_hash(data.password, salt)
    row = db.execute(
        "INSERT INTO accounts (display_name, role) VALUES (%s, %s) RETURNING id, role",
        (data.display_name, data.role),
    ).fetchone()
    result = db.execute(
        """INSERT INTO credentials (account_id,email,salt,password_hash)
           VALUES (%s,%s,%s,%s) ON CONFLICT (email) DO NOTHING""",
        (row["id"], data.email, salt, digest),
    )
    if not result.rowcount:
        raise Conflict("این ایمیل قبلاً ثبت شده است.")
    return Account(**row)
