# API and data contracts

## Language

Text a user can see, including the `detail` string of an error, is Persian. Field names, enum values and stored codes stay English. Validation errors return a generic Persian message without echoing submitted data. `web/lib/api.ts` translates network and timeout errors. Send a portion count as a number or as a string of Persian, Arabic or Latin digits; responses always use numbers. Format dates with `Intl.DateTimeFormat("fa-IR", { timeZone: "Asia/Tehran" })`.

## Running today

FastAPI serves the Next.js static export and the API on one origin. The browser requests `GET /api/health` on load and on **بررسی دوباره** (check again). A successful read of the migrated allocations table yields HTTP 200 and `{"status":"ready"}`. A PostgreSQL connection or query failure yields HTTP 503 and `{"detail":"Database unavailable"}`. This detail is for operators, so it stays English; the page shows its own Persian message. The client also shows a retry action on a timeout or invalid response. A successful check establishes connectivity only.

The [initial SQL migration](../../api/migrations/001_core.sql) creates the shared data model. The [runner](../../api/app/database.py) applies numbered files in lexical order inside a transaction. It records each filename in `schema_migrations` and serializes parallel startup. Keep applied files immutable. Coordinate the next three-digit prefix with Mohammad Ali and test the change on an empty database and an existing schema.

| Table | Relationship | Invariant |
|---|---|---|
| accounts | Parent of all role-owned records | Nonblank display name and one known role |
| offers | A donor owns many offers | Positive portions and a pickup deadline after preparation |
| requests | An institution owns many requests | Positive portions and an ordered receiving window |
| reviews | An offer has zero or one decision | Missing means pending. Rejection needs a reason. |
| allocations | Connects an offer, request and coordinator | Positive portions. P09 will add separate unique constraints on offer_id and request_id in a new migration and enforce exact matches in a transaction. |

The initial migration establishes identifiers and relationships. P05 adds credentials and account identity. P07 adds a table for institution profile details, one row per institution. The API must enforce role and record access for reads and writes. A foreign key verifies existence only.

## Registration and sessions (P05)

Migration 003 adds credentials and sessions without changing existing account IDs. Only donors and institutions may self-register. Emails are trimmed and lowercased before lookup and insertion. Passwords must contain 15–256 characters. Store a random per-account salt and a scrypt digest. Duplicate emails roll back the entire registration.

Registration returns the account ID and role. Sign in separately to receive a Secure, HttpOnly, SameSite=Lax session cookie. The database keeps a digest of the random token for at most 12 hours of access. Each authenticated request looks up the current role. Signing in again replaces the previous session in the same browser. Account routes refuse POSTs marked cross-site or same-site by the browser’s Fetch Metadata headers. Sign-out revokes the current session and clears its cookie. Use HTTPS for deployment and loopback for local browser testing.

Before public deployment, configure request throttling for registration and sign-in on the hosting proxy. The application does not currently enforce a rate limit.

## Institution access (P07)

Migration 002 adds the profile table. The session determines the institution. A missing profile returns 404. Saving the address and contact replaces the current profile. Only institutions can read or write their own profile.

Both request reads enforce the same visibility. Institutions see their own history. Coordinators see only requests with no allocation and a receiving window that has not ended. The page checks `GET /api/me` and only loads the private profile for an institution. Request responses omit contact details and use `Cache-Control: no-store`. A hidden request returns 404. Each result includes `status` (initially `submitted`, then `allocated` when fully reserved) and `outstanding_portions`.

The request form accepts Gregorian dates at Tehran local time (UTC+03:30 for current bookings). API clients send offset-aware timestamps. The list shows Persian calendar dates in Tehran time.

## Proposed slice interfaces for team review

The routes and models exist under `api/app/features/` and answer 501 until their card ships. P07 implements the profile and request routes below. P05 implements registration, sign-in, session lookup and sign-out. Use these examples as fixtures. Soroush coordinates authentication, Mohammad Ali coordinates the data contract and the owner updates the interactive API reference through FastAPI models.

| Card | Proposed operation | Input and observable result |
|---|---|---|
| P05 | `POST /api/accounts` | Send email, password, display name and role. Accept only `donor` or `institution` and return the new ID and role. A repeated email yields 409. |
| P05 | `POST /api/sessions`, `GET /api/me` | Sign in and return the authenticated ID and role. Derive ownership on the server. |
| P05 | `POST /api/sign-out` | Send an empty object. End the session on the server, clear the cookie and return 204. |
| P06 | `POST /api/offers`, `GET /api/offers/{id}` | Submit the offer below. A retry of the same submission returns the original offer. Include the ID, review state, remaining portions and `review_reason`. The reason is null unless the reviewer gave one. |
| P07 | `POST /api/requests`, `GET /api/requests/{id}` | Send food type, portions, receive_from and receive_until. Return them with the ID, status and outstanding portions. A new request is `submitted` with its full amount outstanding. |
| P07 | `POST /api/institution`, `GET /api/institution` | Save or replace the signed-in institution's address and contact, then return them. The name is the account's display name. |
| P08 | `POST /api/offers/{id}/review` | Submit an approved or rejected decision. Store the reviewer and time. Require a reason on rejection. |
| P09 | `POST /api/allocations` | Send offer_id, request_id and portions. Accept only the full quantity of both records. Return the allocation ID and two zero balances. |

Mohammad Ali (Architecture Owner) accepted the registration and institution profile operations on 25 December 2026. Soroush still confirms registration as the P05 owner. The other operations remain proposals.

Sign-out and `review_reason` were proposed on 26 December 2026. Sign-out is implemented on P05. Alireza and Artin confirm `review_reason`, which P06 adds to the offer model.

Reviewers need a pending queue and coordinators need eligible offers and open requests. Alireza and Mohammad Ali own the proposed collection reads `GET /api/offers` and `GET /api/requests`. Coordinators see approved, unexpired offers that have yet to be allocated. Institutions see only their own requests. Coordinators see open requests without private contact details. P09 checks equal quantities, type and receiving window against the chosen request. Agree on role filtering with Soroush, Artin and Mahdi before integrating. Soroush owns registration and privileged role assignment under R3. Staff accounts are pre-provisioned for the demo, so Phase 1 has no role-assignment operation.

Example offer for a synthetic clock set to 1 January 2027 at 09:00 UTC

```json
{
  "food_type": "rice",
  "portions": 20,
  "prepared_at": "2027-01-01T08:30:00Z",
  "pickup_deadline": "2027-01-01T12:00:00Z",
  "storage": "Sealed containers",
  "location": "Demo kitchen"
}
```

Pair it with a request for 20 portions of rice from 10:00 to 11:00 UTC. An approved allocation of 20 leaves zero available and zero outstanding. Use relative times for live demos. Compare times in UTC and display Tehran time.

Fields added in the response after submitting the offer, before P08 review

```json
{"id": 41, "review_state": "pending", "review_reason": null, "remaining_portions": 20}
```

Example response after P09 allocates 20 portions to request 52

```json
{"id": 63, "offer_id": 41, "request_id": 52, "portions": 20, "remaining_portions": 0, "outstanding_portions": 0}
```

Use 401 for a missing session, 403 for a role that may not perform the operation, 404 for a record that is missing or that the account may not see, 409 for conflicting state and 422 for invalid input. P09 locks the offer then the request and rechecks approval, availability, equal quantities, type and time. The [proof scenarios](proof.md) specify expected outcomes. Record TA decisions on [R1–R3](../product/vision.md) before treating the proposed business rules as final.
