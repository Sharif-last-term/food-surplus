from psycopg import Connection

from app.errors import NotFound
from app.features.accounts.models import Account
from app.features.requests.models import FoodRequest, FoodRequestInput, InstitutionProfile


def create(db: Connection, institution: Account, request: FoodRequestInput) -> FoodRequest:
    row = db.execute(
        """INSERT INTO requests (institution_id, food_type, portions, receive_from, receive_until)
           VALUES (%s, %s, %s, %s, %s) RETURNING id""",
        (institution.id, request.food_type, request.portions, request.receive_from, request.receive_until),
    ).fetchone()
    return find(db, institution, row["id"])


# Both reads use the same access policy. Only fully open requests enter the matching queue.
VISIBLE = """
    SELECT r.id, r.food_type, r.portions, r.receive_from, r.receive_until,
           r.portions - COALESCE(sum(a.portions), 0) AS outstanding_portions
    FROM requests r LEFT JOIN allocations a ON a.request_id = r.id
    WHERE ((%(role)s = 'institution' AND r.institution_id = %(account)s)
        OR (%(role)s = 'coordinator' AND r.receive_until > now()))
    AND (%(id)s::bigint IS NULL OR r.id = %(id)s)
    GROUP BY r.id
    HAVING %(role)s = 'institution' OR count(a.id) = 0
    ORDER BY r.id DESC
"""


def find(db: Connection, account: Account, request_id: int) -> FoodRequest:
    row = db.execute(VISIBLE, {"role": account.role, "account": account.id, "id": request_id}).fetchone()
    if not row:
        raise NotFound("درخواست پیدا نشد.")
    return FoodRequest(**row)


def visible_to(db: Connection, account: Account) -> list[FoodRequest]:
    rows = db.execute(VISIBLE, {"role": account.role, "account": account.id, "id": None})
    return [FoodRequest(**row) for row in rows]


def profile(db: Connection, institution: Account) -> InstitutionProfile:
    row = db.execute(
        "SELECT address, contact FROM institution_profiles WHERE institution_id = %s", (institution.id,)
    ).fetchone()
    if not row:
        raise NotFound("اطلاعات مؤسسه هنوز ثبت نشده است.")
    return InstitutionProfile(**row)


def save_profile(db: Connection, institution: Account, profile: InstitutionProfile) -> InstitutionProfile:
    db.execute(
        """INSERT INTO institution_profiles (institution_id, address, contact)
           VALUES (%s, %s, %s)
           ON CONFLICT (institution_id) DO UPDATE
           SET address = excluded.address, contact = excluded.contact""",
        (institution.id, profile.address, profile.contact),
    )
    return profile
