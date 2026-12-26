# CI and release safeguards

## Required repository settings

In **Settings → Rules → Rulesets**, protect the default branch: require pull requests, at least one independent approval, dismissal of stale approvals, conversation resolution, and successful `Backend CI` and `Security and container CI` checks. Restrict force-pushes and branch deletion. Enable secret scanning and push protection where available. Review Dependabot update PRs weekly; do not merge dependency or workflow updates without CI.

Create a GitHub Actions environment named `production`. Add required human reviewers, prevent self-review if supported, and restrict deployments to protected release tags or the approved release branch. Use environment-scoped credentials only; never put production keys in repository-wide secrets. The release workflow scans the image, publishes it with an immutable commit-SHA tag, emits SBOM/provenance, and waits at the production environment gate.

## Deployment integration is intentionally not guessed

The release workflow currently **does not deploy to a runtime**. Configure the production environment's required reviewers and connect the `production-gate` job to the selected hosting provider's deploy action. The deploy action must consume the published image by digest (`image@sha256:...`), verify provenance/attestation, run a pre-deployment database backup and reviewed migration step, perform a health check, and support rollback to the previous digest. Require explicit release approval; never deploy arbitrary pull-request code or a mutable `latest` tag.

Before enabling the job, verify provider OIDC/federated identity, least-privilege deploy role, protected secret scopes, TLS, network restrictions, database migration/rollback policy, and environment-specific health checks. Test the complete release and rollback in staging first.

## Security workflow

`Security and container CI` runs unit tests, Python dependency vulnerability auditing, Bandit static checks, repository secret scanning, and a container scan that fails on unfixed CRITICAL/HIGH issues. Review scanner findings; documented exceptions should be narrowly scoped, time-limited, and tracked. CI is a guardrail, not a security certification.
