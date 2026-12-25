import os
from pathlib import Path
from typing import Annotated

import psycopg
from fastapi import Depends
from psycopg.rows import DictRow, dict_row

MIGRATIONS = Path(__file__).resolve().parents[1] / "migrations"


def connect():
    return psycopg.connect(os.environ["DATABASE_URL"], connect_timeout=3)


def transaction():
    """One transaction per request: commit when the route returns, roll back when it raises."""
    # shortcut: one connection per request, add psycopg_pool when connection setup shows up in latency
    with connect() as connection:
        connection.row_factory = dict_row
        yield connection


# Function scope commits before the response is sent, so a success response means the data is stored.
Database = Annotated[psycopg.Connection[DictRow], Depends(transaction, scope="function")]


def migrate(connection):
    # Serialize concurrent boots before checking the migration ledger.
    with connection.transaction():
        connection.execute("SELECT pg_advisory_xact_lock(470013)")
        connection.execute("CREATE TABLE IF NOT EXISTS schema_migrations (name text PRIMARY KEY)")
        applied = {row[0] for row in connection.execute("SELECT name FROM schema_migrations")}
        for path in sorted(MIGRATIONS.glob("*.sql")):
            if path.name not in applied:
                connection.execute(path.read_text())
                connection.execute("INSERT INTO schema_migrations VALUES (%s)", (path.name,))


if __name__ == "__main__":
    with connect() as connection:
        migrate(connection)
