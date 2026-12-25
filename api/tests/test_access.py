import pytest
from fastapi.testclient import TestClient

from app.database import connect
from app.errors import Conflict
from app.features.accounts.access import current_account
from app.features.accounts.models import Account
from app.features.allocations import service
from app.features.allocations.models import Allocation
from app.main import app

client = TestClient(app)
PUBLIC = {("get", "/api/health"), ("post", "/api/sessions")}
PROTECTED = sorted(
    {(method, path) for path, operations in app.openapi()["paths"].items() for method in operations} - PUBLIC
)
ALLOCATION = {"offer_id": 1, "request_id": 1, "portions": 1}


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
    """Count and remove rows written by the fake allocation service."""

    def count():
        with connect() as db:
            return db.execute("SELECT count(*) FROM accounts WHERE display_name = 'probe'").fetchone()[0]

    yield count
    with connect() as db:
        db.execute("DELETE FROM accounts WHERE display_name = 'probe'")


def write_probe(db):
    db.execute("INSERT INTO accounts (display_name, role) VALUES ('probe', 'donor')")


def test_success_is_committed(sign_in_as, probe, monkeypatch):
    def succeed(db, coordinator, allocation):
        write_probe(db)
        return Allocation(id=1, remaining_portions=0, outstanding_portions=0, **allocation.model_dump())

    monkeypatch.setattr(service, "allocate", succeed)
    sign_in_as("coordinator")
    assert client.post("/api/allocations", json=ALLOCATION).status_code == 201
    assert probe() == 1


def test_business_error_rolls_back(sign_in_as, probe, monkeypatch):
    def fail(db, coordinator, allocation):
        write_probe(db)
        raise Conflict("Only 0 portions remain")

    monkeypatch.setattr(service, "allocate", fail)
    sign_in_as("coordinator")
    response = client.post("/api/allocations", json=ALLOCATION)
    assert (response.status_code, response.json()) == (409, {"detail": "Only 0 portions remain"})
    assert probe() == 0
