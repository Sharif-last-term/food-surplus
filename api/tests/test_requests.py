from datetime import UTC, datetime, timedelta

import pytest
from fastapi.testclient import TestClient

from app.database import connect
from app.features.accounts.access import current_account
from app.features.accounts.models import Account
from app.main import app

client = TestClient(app)


@pytest.fixture
def login():
    ids = []

    def sign_in(role="institution"):
        with connect() as db:
            account_id = db.execute(
                "INSERT INTO accounts(display_name, role) VALUES ('Demo', %s) RETURNING id", (role,)
            ).fetchone()[0]
        ids.append(account_id)
        app.dependency_overrides[current_account] = lambda: Account(id=account_id, role=role)

    yield sign_in
    app.dependency_overrides.pop(current_account, None)
    with connect() as db:
        db.execute("DELETE FROM requests WHERE institution_id = ANY(%s)", (ids,))
        db.execute("DELETE FROM accounts WHERE id = ANY(%s)", (ids,))


def test_private_profile(login):
    login()
    for address in ("First", "Second"):
        profile = {"address": address, "contact": "Demo contact"}
        assert client.post("/api/institution", json=profile).json() == profile
        assert client.get("/api/institution").json() == profile
    assert client.get("/api/institution").headers.get("Cache-Control") == "no-store"
    login()
    assert client.get("/api/institution").status_code == 404
    login("coordinator")
    assert client.get("/api/institution").status_code == 403
    assert client.post("/api/institution", json=profile).status_code == 403


def request_body():
    start = datetime.now(UTC) + timedelta(hours=1)
    return dict(
        food_type="rice",
        portions=20,
        receive_from=start.isoformat(),
        receive_until=(start + timedelta(hours=1)).isoformat(),
    )


def test_request_visibility(login):
    login()
    body = request_body()
    response = client.post("/api/requests", json=body)
    assert response.status_code == 201
    saved = response.json()
    for url in ("/api/requests", f"/api/requests/{saved['id']}"):
        assert client.get(url).headers.get("Cache-Control") == "no-store"
    assert saved["status"] == "submitted"
    assert saved["outstanding_portions"] == 20
    path = f"/api/requests/{saved['id']}"
    assert client.get(path).json() == saved
    assert client.get("/api/requests").json() == [saved]
    login()
    assert client.get(path).status_code == 404
    assert client.get("/api/requests").json() == []
    login("coordinator")
    assert saved in client.get("/api/requests").json()
    assert client.get(path).json() == saved
    assert not {"address", "contact", "institution_id"} & saved.keys()


def test_invalid_requests_leave_no_records(login):
    login()
    body = request_body()
    for change in (
        {"portions": True},
        {"portions": 0},
        {"portions": -1},
        {"portions": 1.5},
        {"food_type": " "},
        {"receive_until": body["receive_from"]},
        {"receive_from": body["receive_until"], "receive_until": body["receive_from"]},
    ):
        assert client.post("/api/requests", json=body | change).status_code == 422
    assert client.get("/api/requests").json() == []
    del body["food_type"]
    assert client.post("/api/requests", json=body).status_code == 422


def test_persian_portions_and_tehran_instants(login):
    login()
    body = request_body() | {
        "portions": "۲۰",
        "receive_from": "2030-01-02T01:00+03:30",
        "receive_until": "2030-01-02T02:00+03:30",
    }
    assert client.post("/api/requests", json=body).status_code == 201
    (saved,) = client.get("/api/requests").json()
    assert saved["portions"] == 20
    assert datetime.fromisoformat(saved["receive_from"]) == datetime(2030, 1, 1, 21, 30, tzinfo=UTC)
    assert datetime.fromisoformat(saved["receive_until"]) == datetime(2030, 1, 1, 22, 30, tzinfo=UTC)


def test_closed_window_excluded_from_matching(login):
    login()
    body = request_body() | {"receive_from": "2020-01-01T10:00Z", "receive_until": "2020-01-01T11:00Z"}
    saved = client.post("/api/requests", json=body).json()
    assert saved in client.get("/api/requests").json()
    login("coordinator")
    assert saved not in client.get("/api/requests").json()
    assert client.get(f"/api/requests/{saved['id']}").status_code == 404


def test_invalid_profile_does_not_replace_saved_data(login):
    login()
    profile = {"address": "Demo address", "contact": "Demo contact"}
    assert client.post("/api/institution", json=profile).status_code == 200
    for invalid in ({"address": "Only address"}, profile | {"contact": " "}, profile | {"address": "A\x00B"}):
        assert client.post("/api/institution", json=invalid).status_code == 422
    assert client.get("/api/institution").json() == profile


def test_request_id_must_fit_database_key(login):
    login()
    assert client.get(f"/api/requests/{2**63}").status_code == 422
