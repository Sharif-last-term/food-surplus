# CI/CD plan

## Continuous work in Phase 1

Mohammad Ali coordinates automated checks and reviews database changes. Artin owns deployment. Contributors coordinate testing and record who ran each check. Record the revision, environment, reviewer, actual result and evidence on the [board](../process/board.md).

For P03, build the web client, apply migrations to an isolated test database and run the API tests and the web format, type and build checks. Demonstrate that a deliberate failing test stops packaging and that the corrected build passes. For P04, verify the deployed page and database connection from outside the team network. Use synthetic data for demonstrations.

## Hosted workflow

The [CI workflow](../../.github/workflows/ci.yml) runs these checks with an isolated PostgreSQL service and uploads the release archive only after a successful job. It has run on GitHub since 25 December 2026. The staging job depends on the successful check job for the same push to `integration`. It downloads the archive from that run, checks its SHA-256 digest and deploys over SSH. The public smoke check verifies the web page, database connectivity, revision header and the sign-in rate limit.

Squash merge feature pull requests into `integration`. Merge the release pull request into `main` with a merge commit. Pull request rules are in [CONTRIBUTING](../../CONTRIBUTING.md).

### Branch and release rules

Production promotion comes with the first release. At the initial staging rollout, the GitHub ruleset blocked force pushes and deletion on the shared branches. Required pull requests, required checks and creation of `main` are tracked in P04.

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

## Staging host

Staging runs at [agile.nodio.site](https://agile.nodio.site) under `/opt/food-surplus-staging`. Docker Compose runs Nginx, FastAPI and PostgreSQL. Only the proxy publishes application ports. The PostgreSQL volume persists across deployments. Use synthetic data for all staging accounts.

Install Docker Engine with Compose and Buildx, Python 3.12 or newer, and Certbot. Configure a Let's Encrypt certificate for the staging domain using the webroot `/var/www/certbot`. Run Certbot's renewal timer and install `scripts/reload-staging-proxy` as a deploy hook. The hook reloads Nginx after a successful renewal.

Install the Dockerfile, Compose file, Nginx template and the deployment scripts at their repository-relative paths under the staging directory. Keep these files root-owned. Create a root-owned `.env` with mode 0600 containing `STAGING_DOMAIN` and a randomly generated hexadecimal `POSTGRES_PASSWORD`. Create a root-owned `releases/` directory. When infrastructure files change, update those files on the host as an administrator.

The GitHub `staging` environment permits deployments from `integration`. Set `STAGING_HOST`, `STAGING_USER`, `STAGING_URL` and `STAGING_KNOWN_HOSTS` as environment variables. Verify the SSH host key through the hosting provider or an existing trusted connection. Store the dedicated SSH private key as the environment secret `STAGING_SSH_KEY`. On the host, give the deploy user's public key the `restrict,command="/opt/food-surplus-staging/scripts/receive-staging"` options. Grant that user passwordless sudo for `/opt/food-surplus-staging/scripts/deploy-staging` only.

To deploy the archive from a successful GitHub run by hand, use a configured local SSH identity with the same restricted deploy command. Run from the directory containing the downloaded release.

```sh
sha256sum --check surplus.tar.gz.sha256
read -r checksum _ < surplus.tar.gz.sha256
ssh "$STAGING_USER@$STAGING_HOST" "deploy $REVISION $checksum" < surplus.tar.gz
```

Set `REVISION` to the full commit SHA shown on that run. For an older run without a checksum file, verify the GitHub artifact ZIP against the run's artifact digest before extracting and hashing the release.

## Failure and recovery

For a failed pre-merge check, the author fixes the problem and reruns the check. If a deployment breaks availability, pause further deployments and restore the last working build when the schema is compatible. For incompatible migrations, Mohammad Ali evaluates data recovery first. Repeat public checks after recovery and record the cause and result.

Archive verification and the image build must succeed before Compose updates the containers. If the new containers fail their health checks, it attempts to restore the previous image. That restores application code and preserves the PostgreSQL volume. Check migration compatibility before any manual rollback. The `current-release` file records the last release that passed container checks, with its commit SHA and archive SHA-256.

## Initial staging rollout

On 30 December 2026, the initial manual rollout used integration revision `64fd48453d609b0102a429bfb55110f15aeb2023` from the [passing CI run](https://github.com/Sharif-last-term/food-surplus/actions/runs/52475271739). The archive SHA-256 was `8457b70c6e09a0d9290c8c3b7a8389abc452fbb61bf1e7a05b21925cf4e2695a`.

An external smoke check observed an HTTP redirect to HTTPS, a successful HTML response with the matching revision header, a ready PostgreSQL-backed API and HTTP 429 after repeated sign-in requests. A Chromium run registered a synthetic donor, verified that duplicate and privileged signups were rejected, signed in, reloaded, signed out and verified that the old session returned HTTP 401.

## Evidence needed

- [ ] P03 — A failed local release check and its passing rerun
- [ ] P04 — TA access, protected main, hosted CI failure and recovery, automated deployment run, revision and public URL accessible to TAs
- [ ] P11 — [Public feature checks](../architecture/proof.md) for an identified revision, plus links to fixes and reruns
- [ ] P12 — Several deployments across the phase linked to their issues and reviewers

[Architecture proof](../architecture/proof.md) · [Documentation](../README.md)
