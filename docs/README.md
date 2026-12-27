# Project documentation

| Folder | Contents |
|---|---|
| [product/](product/) | [Vision](product/vision.md), [glossary](product/glossary.md) |
| [process/](process/) | [Team](process/team.md), [board](process/board.md), [work items](process/work-items.md), [WIP limits](process/wip-limits.md), [prioritization](process/prioritization.md) |
| [architecture/](architecture/) | [Code structure](architecture/overview.md), [contracts](architecture/contracts.md), [proof](architecture/proof.md) |
| [operations/](operations/) | [CI/CD](operations/ci-cd.md) |
| [adr/](adr/) | Decision records |


## Phase 1 plan

**Lean DAD · 12 December 2026 – 1 January 2027 · Five members**

The team will build a web workflow for donating, requesting, reviewing and allocating surplus food. The course brief requires proven architecture by the end of Phase 1, with development, testing and deployment throughout. The four-role demonstration is the team's chosen way to provide that evidence.

### Start here

Set up your clone with the [root README](../README.md) and follow [how we work](../CONTRIBUTING.md). Then:

1. Read the [vision](product/vision.md). For the demo, offer 30 meals, request 20, approve the food and allocate 20. Both parties should see the correct balances after signing in again.
2. Fill in the [kickoff record](process/team.md#kickoff-record). Confirm availability and peer reviewers. Alireza (Product Owner) records stakeholder decisions on the three proposed business rules.
3. Review the [board](process/board.md). Mohammad Ali reviews P01, Soroush reviews P02 and Mahdi reviews P03. Keep the results and decisions with each card.
4. Once P01–P03 pass review, start the five feature slices as capacity opens. Artin takes P04 and P08 separately. P11 requires the hosted build and the complete workflow.

### What to present by 1 January

| Course deliverable | What the teaching assistants can inspect |
|---|---|
| [Vision statement](product/vision.md) | User needs, scope, business rules and measurable outcome |
| [Kanban board](process/board.md) | Current status and dated movement history |
| [Work items](process/work-items.md) | Fourteen cards with owners, dependencies and acceptance criteria |
| [WIP limits](process/wip-limits.md) | Capacity limits and how the team responds to a full queue |
| [Just-in-time prioritization](process/prioritization.md) | A recorded decision explaining why the team chose one card over another |
| [Proven architecture](architecture/proof.md) | A running deployment and observed results for A1–A5 |

Use the [CI/CD plan](operations/ci-cd.md) to record build, test and deployment evidence throughout the phase. Use the [glossary](product/glossary.md) for shared terminology. These documents describe the plan and acceptance criteria. The architecture milestone stays open until the team records the demonstration results.

### Planning targets

| Window | Target |
|---|---|
| 25–26 Dec | First commits and push, teaching assistant access, P01–P03 reviewed. |
| 26–27 Dec | P04: hosted CI, server and a deployed status page. |
| 26–29 Dec | P05–P09 in parallel with plain screens. P13 by 26 December. |
| 30–31 Dec | P10, then P11. |
| 31 Dec–1 Jan | P12 and the first P21 review. |

This plan was proposed on 25 December 2026 and awaits the team's agreement. The original plan expected P01–P03 by 13 December and P05–P09 by 25 December. Neither target was met. As of 27 December, P01 awaits availability from four members, P02 is done and P03 awaits Mahdi's confirmation of the recorded evidence. P05–P09 have scaffolded routes, models and pages, but no working behavior.

Use these dates to review progress. Select work according to the current board and available capacity.
