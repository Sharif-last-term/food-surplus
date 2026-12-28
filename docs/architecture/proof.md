# Proven architecture

## Phase 1 demonstration

P04 establishes external HTTPS access and checks the web page, FastAPI and PostgreSQL. P05 supplies the proposed working feature. P11 verifies it on the deployed revision. The health endpoint alone proves only connectivity.

Use a new synthetic account on an identified build. Run the following checks from outside the team network.

| Check | Expected result |
|---|---|
| Register a donor or institution through the Persian web page. | FastAPI creates one PostgreSQL account. Submitting the same email again returns 409 and creates no second account. |
| Sign in, reload and request the current account. | The session identifies the same account and role. |
| Sign out and retry the protected read using the old session. | The server returns 401. Signing in again restores access to the persisted account. |
| Attempt to register with a staff role. | The server refuses the request and creates no privileged account. |

Record URL, revision, time, tester, expected and actual results, reviewer and evidence links on [P11](https://github.com/Sharif-last-term/food-surplus/issues/13). Redact credentials and cookies. Link defects and reruns. Record whether the milestone was met after verification. If the team substitutes another working feature, document its success, failure and persistence checks before the demonstration.

## Full workflow scenarios

Keep A1–A5 for P06–P10 as their features become available. They are additional evidence for Phase 1. Use independent synthetic fixtures, with receiving open in one hour, closing in two hours and pickup expiring in three hours unless stated otherwise.

| ID | Action | Expected result and evidence |
|---|---|---|
| A1 | Submit a 20-meal donation, retry the same submission, request 20, approve and allocate. Sign in again. | One offer and one allocation persist. Both balances are zero. Capture both views and the allocation ID. |
| A2 | Submit an offer anonymously. As a donor, attempt approval and access another donor's record. | Deny all three requests with 401, 403 and 404 in that order. Attach API test results. |
| A3 | Attempt allocation against one pending and one rejected offer. | Neither creates an allocation. Capture test results and the rejection reason. |
| A4 | Try the exact cutoff, mismatched types, non-overlapping windows and unequal quantities in both directions. | Each attempt fails without changing either balance. Record timestamps and results. |
| A5 | Race two coordinators matching one 20-meal offer to two separate 20-meal requests. Repeat with two offers and one request. | In each race one succeeds, one conflicts and exactly one allocation persists. The unmatched record retains 20. Record both responses and the stored result. |

## Allocation integrity

P09 takes the coordinator from the session. In one transaction, lock the offer first and the request second. Recheck human approval, availability, equal quantities, food type and timing after both locks. Under proposed R2, the later of now and the receiving start must precede both the receiving end and the pickup deadline. Compare instants in UTC.

Insert one allocation for the full quantity or roll back. Derive balances from the allocation. Test a failed write and both races on real PostgreSQL. The [contracts](contracts.md) describe the planned constraints and response fields.

[Work items](../process/work-items.md) · [Documentation](../README.md)
