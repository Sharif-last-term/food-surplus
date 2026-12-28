# Vision Statement

**Surplus Food Coordination helps donors and charities arrange pickup before food expires.** A coordinator can reserve a reviewed donation for one institution while there is still time to collect it. The donor and institution can see the same decision without reconciling separate lists or calls.

## Stakeholders and users

| User | Need and functional requirement |
|---|---|
| Donor | Record food type, number of meals, preparation time, storage conditions, handoff location and pickup deadline. Track review, rejection reason and allocation. |
| Recipient institution | Save an address and contact, request a food type and quantity within a receiving window, and track fulfillment. |
| Food reviewer | Inspect preparation and storage information. Approve or reject food personally. Record the reviewer, time and rejection reason. |
| Coordinator | Match one approved offer to one compatible request. See whether the allocation succeeded and who made it. |
| Driver or volunteer | Accept or decline a mission, start the trip and record arrival or failure. This is future work. |
| Administrator | Manage privileged access under the proposed registration rule. |

People receiving food depend on timely, safe delivery. The project team operates the service. The teaching assistants clarify requirements and assess the product and the team's delivery evidence.

## Phase 1 and product scope

The [TA response recorded on 28 December 2026](https://github.com/Sharif-last-term/food-surplus/issues/15#issuecomment-8135026955) confirms the workflow. One working feature accessible over the internet is sufficient when accompanied by the [course deliverables](../README.md#what-to-present-by-1-january).

The proposed demonstration is registration, sign-in and sign-out on a public HTTPS build. A user can return after signing out and access their own account. [P11](../architecture/proof.md) defines the evidence. Offers, requests, review, allocation and result tracking can follow as capacity allows. Physical delivery and mission management come later.

## Quality requirements in priority order

1. **Security.** Verify identity from the session and check role and record access on the server. Refuse self-assigned staff roles. Test anonymous access, access to another user's records and reuse of a signed-out session. Keep contact details private.
2. **Reliability.** A retry of the same donation submission creates one offer. Two coordinators racing for one offer can produce only one allocation. Reject incompatible matches, roll back failures and verify committed records after reconnecting.
3. **Usability.** At least 90% of test users should register a donation or record a delivery without help. When each task is available, give participants the same scenario and report unaided completions divided by attempts, with counts and observed difficulties. Registration of an account does not measure this target.

Use Persian, right-to-left pages with [consistent terms](glossary.md), Persian and Latin digits, and Persian calendar dates in Tehran time. Store and compare instants in UTC.

## Business rules and open decisions

- **R1 — Quantity.** The TAs said exact matches suffice. We propose positive whole meals and one offer per request, in full. An offer of 20 matches a request for 20. Both balances become zero. An offer of 30 cannot fill that request under this rule. Splitting and multiple destinations are out of scope.
- **R2 — Eligibility.** A human must approve the food. We propose matching food types and requiring time remaining before both pickup and receiving close. The exact cutoff and overlap rule await confirmation.
- **R3 — Registration.** We propose donor and institution self-registration, with administrators granting staff roles. Use pre-provisioned staff for demonstrations. Confirm this policy with the TAs.

[P13](https://github.com/Sharif-last-term/food-surplus/issues/15) tracks the revised vision, remaining decisions and shared AI tool. Workflow confirmation does not imply approval of the entire vision.

## Suggested lifecycles

These are product states suggested by the TAs. Intermediate states may be added when needed. The current schema covers only part of the workflow.

| Entity | Successful path | Other outcomes |
|---|---|---|
| Donation | Registered → under expert review → approved → assigned to a driver → trip started → delivered to the institution | Rejected, failed with reason, or expired |
| Institution request | Submitted → allocated → received | Failed with reason |
| Mission | Registered → accepted → started → completed at destination | Declined or failed |

Allocation and mission creation may happen in one operation. An allocation reserves food. Only a delivery record establishes receipt.

## Technology and risks

A static Next.js site and FastAPI share one origin. PostgreSQL 15 stores accounts and business records. The [architecture proof](../architecture/proof.md) connects these choices to observable tests.

| Risk | Mitigation and evidence |
|---|---|
| A user sees another institution's contact details | Restrict profile reads to the owner and test a second account. |
| A retry duplicates food or a race promises it twice | Test repeated submissions and competing transactions on PostgreSQL. |
| Food expires while the coordinator is deciding | Recheck time after acquiring both locks and test the exact cutoff. |
| A working local build is inaccessible to the TAs | Deploy early, test from outside the team network and retain the revision, URL and recovery evidence. |
