# Vision Statement

## Problem and value

Surplus food has a short pickup window. When offers and needs are tracked separately, coordinators can promise the same food twice or miss the deadline.

**Our vision** is a web service where donors and institutions can see the outcome of their submissions. Coordinators can allocate reviewed food to a real need before pickup closes. Each decision is traceable to a person and quantity.

## Phase 1 experience

| Role | Action | Observable outcome |
|---|---|---|
| Donor | Enter food type, quantity, preparation time, storage conditions, handoff location and pickup deadline. | See the review status and remaining quantity of their offer. |
| Recipient institution | Record institution details, food type, quantity needed and a receiving window. | See the amount allocated and the outstanding need. |
| Food reviewer | Inspect preparation and storage information and decide. | Save the decision, time, reviewer and reason for rejection when applicable. |
| Coordinator | Select a compatible approved offer and request and specify a quantity. | Record one allocation and update both balances. |

All interactive operations require sign-in. The server checks role and record ownership on every operation. A human reviewer decides whether to approve an offer.

## Language

The website is in Persian and reads right to left. It uses the terms in the [glossary](glossary.md), shows dates in the Persian calendar in Tehran time, and accepts Persian and Latin digits.

## Rules proposed for TA review

- **R1 — Quantity.** Use whole meals in Phase 1. Allow partial allocations. The amount must be positive and within both remaining balances.
- **R2 — Time and approval.** Require approval, matching food types and overlapping pickup and receiving windows. Block allocation at or after the cutoff. Display times in Tehran time.
- **R3 — Registration.** Donors and institutions self-register. An administrator grants reviewer and coordinator roles to authorized accounts. Pre-provisioned staff accounts are sufficient for the demo.

## Success criteria

On the deployed site, a donor offers 30 meals and an institution requests 20 of the same type. After approval and allocation of 20, the donor sees 10 left and the institution sees zero outstanding. Reloading preserves both values. Unauthorized actions, rejected or expired offers and concurrent attempts to over-allocate must leave balances consistent.

## Scope boundary

Phase 1 ends at allocation. Physical pickup, delivery, reporting and optional enhancements fall outside this demonstration.

[Documentation](../README.md)
