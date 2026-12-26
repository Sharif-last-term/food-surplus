# Kanban Board

This file is the board until the GitHub board opens. Each card already has a [GitHub issue](https://github.com/Sharif-last-term/food-surplus/issues). When the board opens, Soroush adds the issues, copies the current columns and any history, and replaces the table and log here with a link. From then on, move cards on GitHub only. Each card appears in one column. Use the [backlog](work-items.md) for acceptance criteria and [team table](team.md) for reviewers.

| Column | Cards in pull order | Exit condition |
|---|---|---|
| Backlog | P04, P05, P06, P07, P08, P09, P10, P11, P12, P21 | Prerequisites are satisfied and the team selects the item. |
| Ready | P13 | The owner has capacity and understands acceptance. |
| In Progress | P01 | The owner has prepared the result for a peer to inspect. |
| Review | P02, P03 | A peer has checked the result and resolved findings with the owner. |
| Verify | Empty | The required environment and actual outcome are recorded. |
| Done | Empty | Reopen with a reason if an acceptance condition fails. |

## Next decisions

- **P01.** Soroush opens the GitHub board and records names, availability and common tool use. Mohammad Ali checks all five entries.
- **P02.** Soroush reviews Mahdi's proposed data contract and reproduces the migration and constraint checks.
- **P03.** Mahdi reviews Mohammad Ali's first build and confirms that a failing test blocks packaging.
- **P04.** When hosting is authorized, Artin and Alireza verify an externally reachable staging deployment. Soroush verifies TA access and Mohammad Ali checks the pipeline and branch rules.

The earlier local rehearsal covered connectivity, database constraints, packaging and recovery from a simulated outage. P02 and P03 await peer review. P04 requires separate evidence from staging.

## Updating the board

Check [capacity](wip-limits.md) and [priority](prioritization.md) before each pull. Move the ID and append a dated entry below. For blocked work, keep the card in its current column and record the reason, follow-up owner and next check time.

| Date | Card | From → to | Owner and reviewer | Reason, result or evidence |
|---|---|---|---|---|
| Pending | — | — | — | Replace this row with the first observed move. |

[Documentation](../README.md)
