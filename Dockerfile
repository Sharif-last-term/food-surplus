FROM node:20-alpine AS web-builder
WORKDIR /src/web

COPY web/package.json web/package-lock.json ./
RUN npm ci

COPY web/ ./
RUN npm run build

FROM python:3.12-slim AS runtime
COPY --from=ghcr.io/astral-sh/uv:0.5 /uv /usr/local/bin/uv

WORKDIR /app/api
COPY api/pyproject.toml api/uv.lock ./
RUN uv sync --locked --no-dev

COPY api/app ./app
COPY api/migrations ./migrations
COPY --from=web-builder /src/web/out /app/web/out

ARG APP_REVISION=unknown
ENV APP_REVISION=${APP_REVISION}

EXPOSE 8000
CMD ["sh", "-c", ".venv/bin/python -m app.database && exec .venv/bin/python -m uvicorn app.main:app --host 0.0.0.0 --port 8000"]
