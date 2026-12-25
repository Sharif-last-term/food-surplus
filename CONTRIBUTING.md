# How we work

One page for all five members. Change it through a pull request that the Team Lead reviews.

## Roles

| Role | Person | Decides or leads |
|---|---|---|
| Team Lead (TL) | Soroush Poornasiri | Process, board, WIP limits, blockers |
| Product Owner (PO) | Alireza Vesali | Priority, requirements, acceptance, questions to the teaching assistants |
| Architecture Owner (AO) | Mohammad Ali Mirzayi | Contracts, data model, dependencies, technical decisions |
| Team Member | Seyed Mohammad Mahdi Hosseini | Concurrency tests |
| Team Member | Artin Borghi | Staging deployment, end-to-end tests |

Everyone, including the three leads, delivers a feature slice and reviews others. Slices and reviewer pairs are in [team and roles](docs/process/team.md).

## Milestones

| Milestone (GitHub) | Due | Release tag | Exit |
|---|---|---|---|
| Phase 1 · Lean DAD | 1 January 2027 | `v0.1.0` | [Deliverables](docs/README.md) and proof scenarios A1–A5 on the server |
| Phase 2 · CD Lean | 8 February 2027 | `v1.0.0` | Released product accepted by the teaching assistants |

Every issue belongs to one milestone. Tag the released commit on `main`.

## Tasks

- One card is one outcome a user or reviewer can check, small enough to finish in a few days. Split anything larger.
- IDs are `P01`, `P02` and so on. Never reuse or renumber them. New cards take the next free number.
- A card is a GitHub issue (use the Card template) with an owner, reviewer, acceptance criteria and dependencies. Until the GitHub board opens, [board.md](docs/process/board.md) holds the cards; afterwards GitHub is the only board.
- Columns: Backlog → Ready → In Progress → Review → Verify → Done. Exit conditions are on the [board](docs/process/board.md).
- One active card per person. Respect the [WIP limits](docs/process/wip-limits.md) and pull by the [priority rules](docs/process/prioritization.md).
- Blocked: leave the card in place, add the `blocked` label with the reason, follow-up owner and next check time.
- Record each move on the day it happens.

## Branches

```
main         released only. Changes arrive from integration.
integration  shared staging branch. Changes arrive from feature branches.
feature/p06-food-offer · fix/p09-lock-order · docs/… · chore/…
```

Branch from the latest `integration`. Keep branches short: merge within two or three days.

## Commits

```
type(scope): summary

Why the change is needed, when the diff does not show it.
```

| Part | Rule |
|---|---|
| type | `feat` `fix` `refactor` `test` `docs` `ci` `chore` `revert` |
| scope | the card (`P06`), or `repo` `docs` `ci` `deps` |
| summary | imperative, no final period, whole line 72 characters at most |

- One logical change per commit.
- **No AI co-author or "Generated with" lines.** The hook removes them; CI rejects them.
- Commit with your own account. It is how the teaching assistants see your work. Never commit for a teammate.

## Pull requests

1. Run `./scripts/check`.
2. Open a pull request into `integration`. Title it like a commit. Fill in the template and link the issue.
3. The assigned reviewer reproduces the acceptance criteria. If they are unavailable, another non-author does. Reply within one day.
4. The author fixes findings. The reviewer approves.
5. **Squash merge** into `integration`, so one card reads as one commit.
6. Release: a pull request from `integration` to `main`, merged with a **merge commit**, then tag it.

Keep a pull request under about 400 changed lines, not counting lock files.

## Definition of Done

- Acceptance criteria met, shown with real results.
- Checks pass. Expected result and main failure are tested.
- Reviewed by someone other than the author.
- Text a user sees is Persian and lays out right to left.
- Contracts, board and evidence updated.
- Once staging exists, verified there.

## Communication

- Daily check-in, 10 minutes: blocked work first, then waiting reviews, then the next pull.
- Decisions that are hard to reverse get a short record in [docs/adr/](docs/adr/). The AO reviews technical ones.
- The PO takes questions to the teaching assistants and records each answer, date and effect in the issue.
- The team uses one AI tool, as the course requires. You are responsible for every line you submit.

## Repository settings

Set once by the repository owner, after the repository is public:

| Setting | Value |
|---|---|
| Default branch | `integration` |
| Protect `main` and `integration` | Require a pull request, one approval and the `check` and `conventions` status checks. Block force pushes and deletion |
| Merge methods | Allow squash and merge commits. Disable rebase merging |
| Squash commit message | Pull request title |
| Access | All five members with write access; teaching assistants with read access or higher |
| Milestones and labels | The two milestones above; labels `card`, `bug`, `blocked` |
