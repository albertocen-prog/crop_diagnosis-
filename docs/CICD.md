# CI/CD and deployment checklist

- Run unit, API, migration, image-validation, and security tests in CI.
- Dependency and secret scanning must pass before merge.
- Container images should be reproducible and scanned for vulnerabilities.
- Use staging and production environments with separate databases and storage buckets.
- Deploy database migrations before application rollout with rollback procedures.
- Promote only immutable model and treatment artifact versions.
- Use smoke tests and health checks after deployment.
- Back up PostgreSQL and test object-storage restoration regularly.
- Require manual approval for production and treatment-data releases.
