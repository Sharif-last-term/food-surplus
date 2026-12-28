# Code structure

One deployable app: FastAPI serves the API and the exported Next.js client, with PostgreSQL behind it. Code is grouped by feature, so each member owns one folder on each side. Inside a feature, dependencies point one way.

```
Browser ── web/app/<page> ── web/lib/api.ts
                                  │ HTTP, session cookie
                                  ▼
api/app/features/<feature>/   routes.py ──► service.py ──► rules.py
                              HTTP, roles    SQL, use case   pure decisions
                                                │
                                                ▼
                                           PostgreSQL
```

## Layout

```
api/
  app/
    main.py          assembles routers, error responses, health, web files
    database.py      connection, one transaction per request, migrations
    errors.py        Unauthenticated, Forbidden, NotFound, Conflict, Invalid
    fields.py        input types shared by features
    features/
      accounts/      Soroush · sign-in, session, roles (access.py)
      offers/        Alireza · donor offers
      requests/      Mohammad Ali · institution needs
      reviews/       Artin · food decisions
      allocations/   Mahdi · matching and balances
  migrations/        numbered SQL, never edited once applied
  tests/             run against real PostgreSQL
web/
  app/               one folder per page: sign-in, offers, requests, reviews, allocations
  lib/api.ts         the only place that calls the API
```

## What goes where

| File | Contains | Must not contain |
|---|---|---|
| `models.py` | Input and output shapes, checks on the input alone | SQL, HTTP |
| `routes.py` | URL, allowed roles, one call to the service | SQL, business decisions |
| `service.py` | One function per use case: read, decide, write | FastAPI, status codes |
| `rules.py` | Decisions as plain functions of their arguments, including the current time | SQL, HTTP, clock reads |

Add `rules.py` when a feature has its first real decision. [test_architecture.py](../../api/tests/test_architecture.py) fails when an import breaks the direction.

## Conventions

- **Transactions.** `Database` gives each request one transaction. It commits before the response is sent and rolls back when anything raises. Services do not commit.
- **Errors.** Services and rules raise a class from `errors.py` with a message a user can read. `main.py` sets the status code and `web/lib/api.ts` returns the message to the page.
- **Access.** Every route declares `allow("role")` or `SignedIn`. The service checks record ownership and raises `NotFound` for records the account may not see. A test fails when a new route accepts anonymous calls.
- **Other features' data.** A feature writes only its own tables. It may read or lock another feature's rows in SQL and may import its `rules.py` or `models.py`.
- **Balances.** Calculate them from allocations. Do not store them.

## Building a slice

Routes, models and page already exist, except registration and sign-out (P05) and the institution profile (P07). Unfinished services answer 501 with their card number.

1. Write a test through the API with `TestClient`. Before P05 ships, set the caller with `app.dependency_overrides[current_account]`, as in [test_access.py](../../api/tests/test_access.py). To test the session cookie itself, use `TestClient(app, base_url="https://testserver")`: the cookie is `Secure`, so the default `http` client never sends it back. Add a public route such as registration to `PUBLIC` in that file.
2. Add a migration if the data changes.
3. Put decisions in `rules.py` and test them without a database.
4. Fill in `service.py`.
5. Build the page with `api()` from `web/lib/api.ts` and follow the [Shabnam frontend guide](frontend.md). Reuse the shared styles and components in `web/app/style.css` and `web/app/ui.tsx`. Keep page-specific layout in a CSS module beside the page.

A rule and its use look like this:

```python
# rules.py
def check_deadline(pickup_deadline: datetime, now: datetime) -> None:
    if pickup_deadline <= now:
        raise Invalid("مهلت دریافت گذشته است.")

# service.py
def create(db: Connection, donor: Account, offer: OfferInput) -> Offer:
    rules.check_deadline(offer.pickup_deadline, datetime.now(UTC))
    row = db.execute("INSERT INTO offers (...) VALUES (...) RETURNING id", {...}).fetchone()
    return Offer(id=row["id"], review_state="pending", remaining_portions=offer.portions, **offer.model_dump())
```

## Left out on purpose

No ORM, repository interfaces, dependency injection container, client state library or separate services. Add one when a real problem needs it, with a record in [docs/adr/](../adr/).
