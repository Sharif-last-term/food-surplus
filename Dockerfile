FROM python:3.13-slim
COPY --from=ghcr.io/astral-sh/uv:0.14.0 /uv /usr/local/bin/uv

WORKDIR /app/api
COPY api/pyproject.toml api/uv.lock ./
RUN uv sync --locked --no-dev --no-install-project --no-managed-python

COPY api/app ./app
COPY api/migrations ./migrations
COPY web/out /app/web/out
RUN chmod -R a+rX app migrations /app/web/out

USER 10001:10001
CMD ["sh", "-ec", ".venv/bin/python -m app.database && exec .venv/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --forwarded-allow-ips '*'"]
