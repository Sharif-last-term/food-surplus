# Work Items

## Phase 1 commitment

Each row defines one card on the [board](board.md). P01–P03 cover local readiness. P04 and P11 require hosted evidence. Record local results on the card. IDs remain stable as [priorities change](prioritization.md). Use the [team table](team.md) to assign reviewers. Criteria based on R1–R3 remain proposals pending TA confirmation.

| ID | Outcome | Owner | Start after | Acceptance criteria |
|---|---|---|---|---|
| P01 | Traceable team workspace | Soroush | None | Record the board, five named roles, GitHub usernames, availability, common tool and [setup exercise](team.md#kickoff-record) results. Mohammad Ali verifies all five entries. |
| P02 | Persistent application data | Mahdi | None | Agree on the [API contract](../architecture/contracts.md), example responses and data relationships. Migrate an empty PostgreSQL database. Write and read a sample record. Reject negative amounts and invalid references. |
| P03 | Running application and automated checks | Mohammad Ali | None | A Next.js page receives a FastAPI response. A failing test stops local release packaging. The corrected build passes and produces an archive. |
| P04 | Repeatable internet deployment | Artin | P01, P02, P03 | Once authorized, verify TA access, branch protections and hosted CI failure and recovery under the [delivery plan](../operations/ci-cd.md). Deploy a reviewed change from `integration` to staging over HTTPS. Verify the page and API database connectivity externally. Record the revision. |
| P05 | Sign-in and role boundaries | Soroush | P01, P02, P03 | Donor and institution can register, sign in and sign out. A repeated email is refused. Block anonymous actions, self-granted staff roles and access to another user's records. |
| P06 | Donor posts an offer | Alireza | P01, P02, P03 | Save all [vision fields](../product/vision.md). The donor sees a pending offer with 30 meals left. The donor sees the reason for a rejection. Accept Persian and Latin digits and show dates in the Persian calendar and Tehran time. Reject past deadlines, zero quantity and missing fields. |
| P07 | Institution records a need | Mohammad Ali | P01, P02, P03 | Save the institution's address and contact and a request for 20 meals. Both survive a reload, with 20 meals outstanding. Reject reversed or empty windows and nonpositive amounts. |
| P08 | Reviewer decides on food | Artin | P01, P02, P03 | Only a reviewer can approve a pending offer or reject it with a reason. Save decision, actor and time. Exclude rejected food from eligible offers. |
| P09 | Coordinator allocates within balances | Mahdi | P01, P02, P03 | Allocating 20 of 30 leaves 10 and zero. Reject mismatched types, incompatible times, unapproved offers and excessive amounts. Pass the concurrent allocation test. |
| P10 | Both parties track results | Alireza | P05, P06, P07, P08, P09 | After signing in again, the donor sees 10 left. The institution sees 20 allocated and zero outstanding. Other users cannot see their private details. |
| P11 | Run acceptance scenarios on the server | Artin | P04, P10 | Run the [architecture scenarios](../architecture/proof.md) against an identified build. Log results and retest any blocking defects after fixes. Record whether the architecture milestone is met. |
| P12 | TA review and evidence handoff | Soroush | P11 | Six deliverables, board, pipeline run and site are accessible. Record feedback or outstanding questions and follow-up owners. |
| P13 | Agreed vision, rules and AI tool | Alireza | None | Record the TAs' response to the vision and their answer on the shared AI tool, with dates. Confirm or change R1, R2 and R3. List affected cards and documents. |
| P21 | Flow measured from the board | Mahdi | P01 | Calculate lead time, cycle time, throughput and the age of active cards from real board history. Name the main bottleneck and one action. State missing data; never estimate or backdate it. |

P13 and P21 were proposed on 25 December 2026 and await the team's agreement. P14–P20 are not in use.

**Parallel start.** After P01–P03, all five slices are eligible for local development. Artin takes P04 or P08 one at a time. Use test identities, mock responses and seeded records locally. Seed a pending offer for P08 and an approved offer plus a request for P09. Before closing each slice, verify the real UI, API and database path with access controls enabled.

**Definition of Done.** The shared rules are in [how we work](../../CONTRIBUTING.md#definition-of-done). In addition, P02, P03 and P05–P10 require passing checks and peer verification against the real local stack. P04 proves deployment and P11 reruns the integrated workflow on the externally accessible build.

[Documentation](../README.md)
