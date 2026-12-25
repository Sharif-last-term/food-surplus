"""Keep the import direction in docs/architecture/overview.md: routes -> service -> rules."""

import ast
from pathlib import Path

import pytest

FEATURES = Path(__file__).resolve().parents[1] / "app" / "features"
FORBIDDEN = {
    "rules.py": ("fastapi", "psycopg", "app.database", ".service", ".routes", ".access"),
    "service.py": ("fastapi", "app.database", ".routes", ".access"),
    "models.py": ("fastapi", "psycopg", "app.database", ".service", ".routes", ".access"),
}


def imports(source: str) -> list[str]:
    names = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Import):
            names += [alias.name for alias in node.names]
        elif isinstance(node, ast.ImportFrom):
            names += [f"{node.module}.{alias.name}" for alias in node.names]
    return names


def violations(filename: str, source: str) -> list[str]:
    return [
        name
        for name in imports(source)
        for part in FORBIDDEN[filename]
        if f".{part.strip('.')}." in f".{name}."
    ]


def test_checker_finds_a_violation():
    assert violations("rules.py", "from app.features.offers import service")
    assert violations("service.py", "from fastapi import HTTPException")
    assert not violations("service.py", "from app.features.offers import rules")


@pytest.mark.parametrize("path", [p for name in FORBIDDEN for p in FEATURES.rglob(name)], ids=str)
def test_import_direction(path):
    assert violations(path.name, path.read_text()) == []
