# Team and Roles

## Members

| ID | Name                          | DAD role           | GitHub      | Email                        |
| -- | ----------------------------- | ------------------ | ----------- | ---------------------------- |
| M1 | Soroush Poornasiri            | Team Lead          | `seenpeh`   | seenpeh@gmail.com            |
| M2 | Alireza Vesali                | Product Owner      | `AlirezaVesali` | alireza.vesali2210@gmail.com |
| M3 | Mohammad Ali Mirzayi          | Architecture Owner | `moalimir` | moalimirinfinity@gmail.com   |
| M4 | Artin Barghi                  | Team Member        | `artinartin` | To be added                  |
| M5 | Seyed Mohammad Mahdi Hosseini | Team Member        | `teibur` | mohammad06mahdi@gmail.com    |

The team chose to list email addresses here, so they are public with the repository. The IDs stay stable. The other documents use first names: Soroush, Alireza, Mohammad Ali, Artin and Mahdi.

## Who does what

Each member delivers one feature across the interface, database and tests, and reviews a teammate. A lead role adds decisions; it does not remove a feature.

| Member       | Feature                                  | Cards         | Also responsible for                                                                                                           | Work reviewed by |
| ------------ | ---------------------------------------- | ------------- | ------------------------------------------------------------------------------------------------------------------------------ | ---------------- |
| Soroush      | Registration, sign-in and access control | P01, P05, P12 | Daily check-in, board, WIP limits, blockers, TA access                                                                         | Mohammad Ali     |
| Alireza      | Food offers and donor balance            | P06, P10, P13 | Backlog priority, TA questions, acceptance, demo                                                                               | Artin            |
| Mohammad Ali | Institution requests and tracking        | P03, P07      | API contract, data model, migrations, architecture proof, build, automated checks, shared form patterns, status labels, errors | Mahdi            |
| Artin        | Food review and decisions                | P04, P08, P11 | Staging deployment, end-to-end testing, defect coordination                                                                    | Alireza          |
| Mahdi        | Manual matching, allocation and balances | P02, P09, P21 | Concurrency tests                                                                                                              | Soroush          |

Artin has three cards and one person holds one active card. Agree early who pairs on P04 or takes over P08, and record it on the board.

## Lead roles

| Role                    | Held by      | Accountable for                                                                                                                                                                   |
| ----------------------- | ------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Team Lead (TL)          | Soroush      | Runs the daily check-in, keeps the board and WIP limits, clears blockers and keeps work traceable for the teaching assistants. Coordinates the team without assigning every task. |
| Product Owner (PO)      | Alireza      | Owns the vision and backlog order, takes questions to the teaching assistants, records decisions on R1–R3, accepts finished outcomes and leads the demo.                          |
| Architecture Owner (AO) | Mohammad Ali | Guides technical decisions: API contract, data model and balance rules. Tracks technical risks and refactoring, and confirms that A1–A5 prove the architecture.                   |

Nobody approves their own work. The reviewer above checks it, except P13, which Soroush reviews.

## Kickoff record

Soroush fills in this table during P01. Each member uses the shared tool to identify the owner, reviewer and prerequisites for P09, then predicts the outcome of [scenario A5](../architecture/proof.md#proof-scenarios-for-p11). Check the answer against the work items and record the result.

**Shared AI tool** — Not chosen. Codex and Claude Code are the candidates. The course brief recommends GapGPT, GitHub Copilot, Cursor and Windsurf, so Alireza first asks the teaching assistants whether another tool is acceptable.

| Member       | Availability | Exercise evidence |
| ------------ | ------------ | ----------------- |
| Soroush      | Pending      | Pending           |
| Alireza      | Pending      | Pending           |
| Mohammad Ali | Pending      | Pending           |
| Artin        | Pending      | Pending           |
| Mahdi        | Pending      | Pending           |

## Vertical slice ownership

Soroush, Alireza, Mohammad Ali, Artin and Mahdi own P05 to P09 in that order. Each delivers their screens, API routes, database changes and tests. Alireza builds the donor balance view and Mohammad Ali builds the institution balance view. In P10 they verify both views against real allocations. Everyone shares responsibility for reviews, tests and pipeline fixes.

## Working agreements

- The teaching assistants are the stakeholders. Alireza (Product Owner) brings them ambiguous cases with examples and records each answer, date and impact in the relevant issue.
- Record the owner, review, checks and evidence on the card. Use individual accounts and link each issue to its pull request. Soroush verifies TA access.
- The reviewer runs the change and checks acceptance criteria. Any other member except the author can cover an unavailable reviewer. The author resolves findings.
- All five members must use **the same AI tool**. Confirm the choice and everyone's access before development. Record the choice and one example of use per person in the kickoff record. Use synthetic data and keep secrets out of prompts.
- At the daily check-in, address blocked work and pending reviews first. If one person is overloaded, agree on a new owner for the next item and update the board.

[Documentation](../README.md)
