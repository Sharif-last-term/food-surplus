# How we work

One page for all five members. Change it through a pull request that the Team Lead reviews.

## Roles

| Role | Person | Decides or leads |
|---|---|---|
| Team Lead (TL) | Soroush Poornasiri | Process, board, WIP limits, blockers |
| Product Owner (PO) | Alireza Vesali | Priority, requirements, acceptance, questions to the teaching assistants |
| Architecture Owner (AO) | Mohammad Ali Mirzayi | Contracts, data model, dependencies, technical decisions |
| Team Member | Seyed Mohammad Mahdi Hosseini | Concurrency tests |
| Team Member | Artin Barghi | Staging deployment, end-to-end tests |

Everyone, including the three leads, delivers a feature slice and reviews others. Slices and reviewer pairs are in [team and roles](docs/process/team.md).

## Milestones

| Milestone (GitHub) | Due | Release tag | Exit |
|---|---|---|---|
| Phase 1 · Lean DAD | 1 January 2027 | `v0.1.0` | [Course deliverables](docs/README.md) and [one working feature on a public build](docs/architecture/proof.md) |
| Phase 2 · CD Lean | 8 February 2027 | `v1.0.0` | Released product accepted by the teaching assistants |

Every issue belongs to one milestone. Tag the released commit on `main`.

## Tasks

- One card is one outcome a user or reviewer can check, small enough to finish in a few days. Split anything larger.
- IDs are `P01`, `P02` and so on. Never reuse or renumber them. New cards take the next free number.
- A card is a [GitHub issue](https://github.com/Sharif-last-term/food-surplus/issues) (use the Card template) with an owner, reviewer, acceptance criteria and dependencies. The [GitHub project](https://github.com/orgs/Sharif-last-term/projects/2) is the only board.
- Columns: Backlog → Ready → In Progress → Review → Verify → Done. Exit conditions are in the [project's README](https://github.com/orgs/Sharif-last-term/projects/2).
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

- One logical change per commit. Write the message however you like.
- Anyone on the team may commit, push or open a pull request for a teammate. If they already made the commits, push those commits with their authorship intact.
- When committing a teammate's work, use `git commit --author="Name <email>"` with their chosen Git identity. Keep your own committer identity and push with your own account. No account sharing is needed.
- For shared work, credit the other contributors with `Co-authored-by: Name <email>` trailers. Describe who did what in the pull request so reviewers can trace contributions even when someone else submits it.

## Pull requests

1. Run `./scripts/check`.
2. Open a pull request into `integration`. Give it a short, clear title. Fill in the template and link the issue.
3. The assigned reviewer reproduces the acceptance criteria. If they are unavailable, another non-author does. Reply within one day.
4. The contributors fix findings. A teammate who did not author the work verifies the result. Record the review even if GitHub allows a merge without it.
5. **Squash merge** into `integration`, so one card reads as one commit. Check the final author and commit message before merging. Preserve contributor credit in the squash message with human co-author trailers where needed.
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

Target settings, set by a repository admin. [CI/CD](docs/operations/ci-cd.md#branch-and-release-rules) records what is still missing:

| Setting | Value |
|---|---|
| Default branch | `integration` |
| Protect `main` and `integration` | Require a pull request and the `check` status check. Approval is recommended, not required. Block force pushes and deletion |
| Merge methods | Allow squash and merge commits. Disable rebase merging |
| Squash commit message | Pull request title plus any contributor trailers |
| Access | All five members with write access; teaching assistants with read access or higher |
| Milestones and labels | The two milestones above; labels `card`, `bug`, `blocked` |
