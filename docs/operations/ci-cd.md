# CI/CD plan

## Continuous work in Phase 1

Mohammad Ali coordinates automated checks and reviews database changes. Artin owns deployment. Contributors coordinate testing and record who ran each check. Record the revision, environment, reviewer, actual result and evidence on the [board](../process/board.md).

For P03, build the web client, apply migrations to an isolated test database and run the API tests and the web format, type and build checks. Demonstrate that a deliberate failing test stops packaging and that the corrected build passes. For P04, verify the deployed page and database connection from outside the team network. Use synthetic data for demonstrations.

## Hosted workflow

The [CI workflow](../../.github/workflows/ci.yml) runs these checks with an isolated PostgreSQL service and uploads the release archive only after a successful job. It has run on GitHub since 25 December 2026. No staging host or deployment job exists yet. P04 adds them. Check that the team and TAs can reach the host and that GitHub can deploy to it. Prefer a domestic provider where practical.

Squash merge feature pull requests into `integration`. Merge the release pull request into `main` with a merge commit. Pull request rules are in [CONTRIBUTING](../../CONTRIBUTING.md).

### Branch and release rules

These rules and the table below are the target. Today the workflow only checks the change and uploads the archive. P04 adds the checksum, the staging deployment and the hosted smoke test. Production promotion comes with the first release. GitHub currently blocks only force pushes and deletion on the shared branches; it does not yet require a pull request or a passing `check`. The `main` branch does not exist yet. P04 completes both.

1. Start every feature from the latest `integration` commit on a new branch such as `feature/p06-food-offer`. Target `integration` in the feature PR and require passing checks before merge. Ask for a peer review.
2. Use `integration` as the shared merge branch and staging deployment source. The team and TAs verify features in staging.
3. Protect `main` in GitHub. Block direct pushes, force pushes and deletion. Require a release PR from `integration`, passing required checks and, when possible, a peer review. Deploy production only from `main`.
4. Link evidence for the verified staging commit in the `integration` → `main` release PR. If `integration` advances before merge, verify the new commit before release.

| Trigger | Action and pass condition | Owner |
|---|---|---|
| Pull request opened or updated | Migrate an empty test PostgreSQL database and run FastAPI tests. Pass the web format check, type check and build. Run the web client's API helper tests. Pages have no automated browser tests yet. | Mohammad Ali and author |
| Before merge | Reviewer checks acceptance criteria. Failed checks block the merge. Review is recommended, not enforced. | Card reviewer |
| Merge to `integration` | Package the tested build. Record the commit and artifact checksum. Deploy that build to staging and run the smoke test. | Artin with Mohammad Ali |
| Release PR merged to `main` | Record the release commit. Verify the approved staging artifact and promote it to production. Run the smoke test again. | Artin with Mohammad Ali |
| After deployment | Check the public web page, API response and server-side database connectivity. As features become available, run the main workflow with test accounts. | Artin and card owner |
| Verification complete | Attach the successful run, revision, URL and test outcome to the card. | Card owner |

Keep deployment and database credentials out of the repository and logs. Scope deployment secrets to the deployment environment. Separate synthetic test data from user data.

## Failure and recovery

For a failed pre-merge check, the author fixes the problem and reruns the check. If a deployment breaks availability, pause further deployments and restore the last working build when the schema is compatible. For incompatible migrations, Mohammad Ali evaluates data recovery first. Repeat public checks after recovery and record the cause and result.

## Evidence needed

- [ ] P03 — A failed local release check and its passing rerun
- [ ] P04 — TA access, protected main, hosted CI failure and recovery, automated deployment run, revision and public URL accessible to TAs
- [ ] P11 — [Public feature checks](../architecture/proof.md) for an identified revision, plus links to fixes and reruns
- [ ] P12 — Several deployments across the phase linked to their issues and reviewers

[Architecture proof](../architecture/proof.md) · [Documentation](../README.md)
