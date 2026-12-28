import pytest
from fastapi.testclient import TestClient

from app.database import connect
from app.errors import Conflict
from app.features.accounts.access import current_account
from app.features.accounts.models import Account
from app.features.requests import service
from app.features.requests.models import FoodRequest
from app.main import app

client = TestClient(app)
PUBLIC = {("post", "/api/accounts"), ("get", "/api/health"), ("post", "/api/sessions")}
PROTECTED = sorted(
    {(method, path) for path, operations in app.openapi()["paths"].items() for method in operations} - PUBLIC
)
FOOD_REQUEST = {
    "food_type": "rice",
    "portions": 1,
    "receive_from": "2027-01-01T10:00:00Z",
    "receive_until": "2027-01-01T11:00:00Z",
}


@pytest.fixture
def sign_in_as():
    def sign_in(role):
        app.dependency_overrides[current_account] = lambda: Account(id=1, role=role)

    yield sign_in
    app.dependency_overrides.clear()


@pytest.mark.parametrize(("method", "path"), PROTECTED)
def test_anonymous_is_rejected(method, path):
    path = path.replace("{offer_id}", "1").replace("{request_id}", "1")
    assert client.request(method, path).status_code == 401


@pytest.mark.parametrize(
    ("role", "method", "path"),
    [
        ("institution", "post", "/api/offers"),
        ("institution", "get", "/api/offers"),
        ("donor", "post", "/api/requests"),
        ("donor", "get", "/api/requests"),
        ("donor", "post", "/api/offers/1/review"),
        ("coordinator", "post", "/api/offers/1/review"),
        ("reviewer", "post", "/api/allocations"),
    ],
)
def test_wrong_role_is_rejected(sign_in_as, role, method, path):
    sign_in_as(role)
    assert client.request(method, path).status_code == 403


def test_rejection_needs_a_reason(sign_in_as):
    sign_in_as("reviewer")
    for body in ({"decision": "rejected"}, {"decision": "rejected", "reason": "  "}):
        assert client.post("/api/offers/1/review", json=body).status_code == 422


@pytest.fixture
def probe():
    """Count and remove rows written by the fake request service."""

    def count():
        with connect() as db:
            return db.execute("SELECT count(*) FROM accounts WHERE display_name = 'probe'").fetchone()[0]

    yield count
    with connect() as db:
        db.execute("DELETE FROM accounts WHERE display_name = 'probe'")


def write_probe(db):
    db.execute("INSERT INTO accounts (display_name, role) VALUES ('probe', 'donor')")


def test_success_is_committed(sign_in_as, probe, monkeypatch):
    def succeed(db, institution, request):
        write_probe(db)
        return FoodRequest(id=1, outstanding_portions=1, **request.model_dump())

    monkeypatch.setattr(service, "create", succeed)
    sign_in_as("institution")
    assert client.post("/api/requests", json=FOOD_REQUEST).status_code == 201
    assert probe() == 1


def test_business_error_rolls_back(sign_in_as, probe, monkeypatch):
    def fail(db, institution, request):
        write_probe(db)
        raise Conflict("Only 0 portions remain")

    monkeypatch.setattr(service, "create", fail)
    sign_in_as("institution")
    response = client.post("/api/requests", json=FOOD_REQUEST)
    assert (response.status_code, response.json()) == (409, {"detail": "Only 0 portions remain"})
    assert probe() == 0
