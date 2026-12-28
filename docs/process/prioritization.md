# Just-in-Time Prioritization

## Choosing the next item

Alireza (Product Owner) and the affected members revisit priorities when Ready has a vacancy, TA needs change or work is blocked. Move only dependency-free items into Ready. Leave the rest open to reprioritization.

1. Finish active work first. Restore a broken deployment or correct bad data writes before adding a feature.
2. Prefer work that unlocks more of the demo or tests a significant technical risk early.
3. Break ties in favor of a smaller item with an available owner and reviewer. Keep at most three cards in Ready.
4. Record the time, rationale, deferred item and owner on the card. Link TA feedback when it drove the change.

## Proposed decision points

| Trigger | Choice and rationale |
|---|---|
| Kickoff | Prepare P01, P02 and P03 to test access, persistence and the web-to-API connection early. |
| P01–P03 complete | Prioritize P04 and P05 for the [public demonstration](../architecture/proof.md). Pull P06 and P07 as capacity opens. |
| Hosting authorized after P01–P03 | Prioritize P04 at the next opening for Artin. If Artin owns P08, finish it first. |
| As slices finish | After P04 and P05, run P11 without waiting for P10. Verify the four-role workflow separately as P06–P10 ship. |
| Before handoff | Reserve capacity for P11 and P12. Defer cosmetic work if time is short. Preserve permission and balance checks. |

**Hypothetical decision.** Two simultaneous allocations reserve the same offer in P09. Keep P09 open. Mahdi fixes the transaction and Soroush reviews the concurrency test. Defer P10 until the fix passes. This example does not represent actual team history.

[WIP limits](wip-limits.md) · [Documentation](../README.md)
