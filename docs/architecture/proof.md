# Proven Architecture

## Status and design decision

The proposed design serves the Next.js export and FastAPI from one process. A health request checks PostgreSQL connectivity. P11 requires the full four-role scenario on an internet-accessible build. The following responsibilities describe the target for P05–P10.

| Component | Responsibility | Rationale |
|---|---|---|
| Next.js with React | Role-specific forms, errors and refreshed status views | All roles share one interface. |
| FastAPI | Sign-in, authorization, validation, review decisions and allocation | Direct API calls follow the same rules as the web interface. |
| PostgreSQL | Users, offers, requests, reviews and allocations | A transaction commits or cancels the effect on both balances together. |

The browser accesses the web app and API only. For interactive features the server must take identity from an authenticated session and verify ownership and roles independently of browser input. Database credentials stay on the server.

The [code structure](overview.md) shows how these parts are organized, and the [contracts](contracts.md) define each operation.

## Data and invariants

- Each offer belongs to a donor and each request to an institution. Offers start pending and a reviewer approves or rejects them. Store reviewer ID, time and a reason on rejection.
- An allocation records offer, request, coordinator, meal count and timestamp. Each balance equals its original amount minus its recorded allocations. Track review status separately from fulfillment.
- To allocate, check the coordinator's role. In one transaction, lock the offer row first and the request row second. After obtaining both locks, recheck balances, approval, type and timing.
- Under R2, the later of now and the receiving start must precede both the receiving end and the pickup deadline. Compare server timestamps in UTC.
- If every check passes, insert one allocation. Otherwise commit no changes and show the reason.

## Proof scenarios for P11

Use independent synthetic fixtures for each row. Set times relative to the test run. By default, the receiving window opens in one hour, closes in two hours and pickup expires in three hours.

| ID | Action | Expected result and evidence |
|---|---|---|
| A1 | Use four accounts to offer 30 meals, request 20, approve and allocate 20. Sign in again. | Views show 10 left and zero outstanding. Capture both views and the allocation ID. |
| A2 | Submit an offer anonymously. As a donor, attempt approval and access another donor's record. | Deny all three requests with 401, 403 and 404 in that order. Attach API test results. |
| A3 | Attempt allocation against one pending and one rejected offer. | Neither creates an allocation. Capture test results and the rejection reason. |
| A4 | Open a valid offer and submit at the exact cutoff. Separately test mismatched types and non-overlapping windows. | All three fail with unchanged balances. Record timestamps and results. |
| A5 | Two coordinators simultaneously request 20 each from one 30-meal offer for separate requests. | Exactly one 20-meal allocation succeeds. Ten remain. Record both responses and the stored total. |

**Recording results.** For each scenario in P11, record revision, environment URL, timestamp, tester, actual result and evidence link. Link failing issues and reruns. Keep the milestone open until passing results are recorded.

[Work items](../process/work-items.md) · [Documentation](../README.md)
