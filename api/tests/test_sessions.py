from uuid import uuid4

import pytest
from fastapi.testclient import TestClient

from app.database import connect
from app.main import app


@pytest.fixture
def registration():
    email = f"{uuid4()}@example.test"
    yield dict(email=email, password=uuid4().hex, display_name="Demo", role="institution")
    with connect() as db:
        db.execute(
            "DELETE FROM accounts WHERE id IN (SELECT account_id FROM credentials WHERE email=%s)", (email,)
        )


@pytest.mark.parametrize("role", ["donor", "institution"])
def test_registration(registration, role):
    client = TestClient(app)
    data = registration | {"role": role}
    response = client.post("/api/accounts", json=data)
    assert response.status_code == 201
    assert response.json() == {"id": response.json()["id"], "role": role}
    assert client.post("/api/accounts", json=data | {"email": data["email"].upper()}).status_code == 409


def test_rejects_staff_and_redacts_validation_errors(registration):
    client = TestClient(app)
    for role in ["reviewer", "coordinator", "admin", "driver"]:
        assert client.post("/api/accounts", json=registration | {"role": role}).status_code == 422
    response = client.post("/api/accounts", json=registration | {"password": "short-secret"})
    assert response.status_code == 422
    assert "short-secret" not in response.text
    assert client.post("/api/accounts", json=registration).status_code == 201


def test_real_session(registration):
    client = TestClient(app, base_url="https://testserver")
    account = client.post("/api/accounts", json=registration).json()
    credentials = {key: registration[key] for key in ("email", "password")}
    assert client.post("/api/sessions", json=credentials | {"password": uuid4().hex}).status_code == 401
    assert client.get("/api/me").status_code == 401
    response = client.post("/api/sessions", json=credentials)
    assert response.json() == account
    assert all(
        flag in response.headers["set-cookie"].lower() for flag in ("httponly", "secure", "samesite=lax")
    )
    token = client.cookies["session"]
    assert client.get("/api/me").json() == account
    assert client.post("/api/institution", json={"address": "Demo", "contact": "Test"}).status_code == 200
    assert client.post("/api/sign-out", json={}).status_code == 204
    assert "session" not in client.cookies
    assert client.get("/api/me", headers={"cookie": f"session={token}"}).status_code == 401
    assert client.post("/api/sessions", json=credentials).json() == account
    assert client.cookies["session"] != token
    assert client.get("/api/institution").json()["address"] == "Demo"


def test_real_sessions_isolate_institutions(registration):
    first = TestClient(app, base_url="https://testserver")
    second = TestClient(app, base_url="https://testserver")
    other = registration | {"email": f"{uuid4()}@example.test"}
    try:
        for client, data in ((first, registration), (second, other)):
            assert client.post("/api/accounts", json=data).status_code == 201
            credentials = {key: data[key] for key in ("email", "password")}
            assert client.post("/api/sessions", json=credentials).status_code == 201
        assert first.post("/api/institution", json={"address": "Demo", "contact": "Test"}).status_code == 200
        assert second.get("/api/institution").status_code == 404
        request = {
            "food_type": "rice",
            "portions": "۲۰",
            "receive_from": "2030-01-02T11:00+03:30",
            "receive_until": "2030-01-02T12:00+03:30",
        }
        created = first.post("/api/requests", json=request)
        assert created.status_code == 201
        assert second.get("/api/requests").json() == []
        assert second.get(f"/api/requests/{created.json()['id']}").status_code == 404
    finally:
        with connect() as db:
            db.execute(
                "DELETE FROM requests WHERE institution_id IN "
                "(SELECT account_id FROM credentials WHERE email=%s)",
                (registration["email"],),
            )
            db.execute(
                "DELETE FROM accounts WHERE id IN (SELECT account_id FROM credentials WHERE email=%s)",
                (other["email"],),
            )


def test_sign_in_replaces_previous_browser_session(registration):
    client = TestClient(app, base_url="https://testserver")
    assert client.post("/api/accounts", json=registration).status_code == 201
    credentials = {key: registration[key] for key in ("email", "password")}
    assert client.post("/api/sessions", json=credentials).status_code == 201
    previous = client.cookies["session"]
    assert client.post("/api/sessions", json=credentials).status_code == 201
    assert client.get("/api/me").status_code == 200
    assert client.get("/api/me", headers={"cookie": f"session={previous}"}).status_code == 401


def test_cross_site_auth_writes_are_denied(registration):
    client = TestClient(app, headers={"Sec-Fetch-Site": "cross-site"})
    for path in ("accounts", "sessions", "sign-out"):
        assert client.post(f"/api/{path}", json=registration).status_code == 403


def test_invalid_email(registration):
    client = TestClient(app)
    for email in ("a@b..test", "a@-b.test", "a@example.", ".a@example.test"):
        assert client.post("/api/accounts", json=registration | {"email": email}).status_code == 422
