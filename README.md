# Surplus Food Coordination

A five-person course project connecting food donors, recipient institutions, food reviewers and coordinators. The website is in Persian.

Today the app checks web → FastAPI → PostgreSQL and has a scaffolded page and API for each feature. The [Phase 1 plan](docs/README.md) prioritizes a public registration and sign-in demo. P06–P10 cover the wider food workflow.

## First run

You need Git, Node.js 24, [uv](https://docs.astral.sh/uv/) (it installs Python 3.13), curl, Docker and the [GitHub CLI](https://cli.github.com/). Use macOS, Linux or WSL.

```sh
git clone https://github.com/Sharif-last-term/food-surplus.git
cd food-surplus
./scripts/setup
./scripts/check
./scripts/dev
```

Open http://127.0.0.1:8000 for registration and sign-in. The footer should show **همه سرویس‌ها متصل‌اند** (all services connected). The API reference is at `/docs`.

Without Docker, run PostgreSQL 15 yourself, create two databases and set `DATABASE_URL` and `TEST_DATABASE_URL`.

## Where things are

| Need | Read |
|---|---|
| Team process: tasks, branches, commits, reviews | [CONTRIBUTING.md](CONTRIBUTING.md) |
| Phase 1 plan, board and deliverables | [docs/](docs/README.md) |
| Shabnam interface and shared styles | [Frontend guide](docs/architecture/frontend.md) |
| Code structure and where to put things | [docs/architecture/overview.md](docs/architecture/overview.md) |
| API and data contracts | [docs/architecture/contracts.md](docs/architecture/contracts.md) |
| Decisions | [docs/adr/](docs/adr/) |
| Deployment | [docs/operations/ci-cd.md](docs/operations/ci-cd.md) |
