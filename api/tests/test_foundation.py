import psycopg
import pytest
from fastapi.testclient import TestClient

from app import main
from app.database import connect, migrate

client = TestClient(main.app)


def test_migration_and_constraints():
    with connect() as db:
        # Keep test records and DDL inside a disposable schema and transaction.
        with db.transaction(force_rollback=True):
            db.execute("CREATE SCHEMA foundation_test")
            db.execute("SET LOCAL search_path TO foundation_test")
            migrate(db)
            donor = db.execute(
                "INSERT INTO accounts (display_name, role) VALUES ('Demo', 'donor') RETURNING id"
            ).fetchone()[0]
            offer = """INSERT INTO offers
                       (donor_id, food_type, portions, prepared_at, pickup_deadline, storage, location)
                       VALUES (%s, 'rice', %s, now(), now() + interval '1 hour', 'sealed', 'kitchen')"""
            db.execute(offer, (donor, 30))
            migrate(db)
            assert db.execute("SELECT portions FROM offers").fetchall() == [(30,)]
            for quantity in (0, -1):
                with pytest.raises(psycopg.errors.CheckViolation), db.transaction():
                    db.execute(offer, (donor, quantity))
            with pytest.raises(psycopg.errors.ForeignKeyViolation), db.transaction():
                db.execute(offer, (-1, 10))


def test_ready():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


def test_unavailable(monkeypatch):
    def offline():
        raise psycopg.OperationalError("private connection details")

    monkeypatch.setattr(main, "connect", offline)
    response = client.get("/api/health")
    assert response.status_code == 503
    assert response.json() == {"detail": "Database unavailable"}


def test_export():
    response = client.get("/")
    assert response.status_code == 200
    assert '<html lang="fa" dir="rtl">' in response.text
    assert "هماهنگی غذای مازاد" in response.text


def test_missing_page_is_persian():
    response = client.get("/no-such-page")
    assert response.status_code == 404
    assert "صفحه پیدا نشد" in response.text
