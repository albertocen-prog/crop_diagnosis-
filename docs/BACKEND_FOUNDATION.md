# Backend foundation runbook

## Scope and release status

This change establishes the PostgreSQL migration, connection-pool, CI, production configuration, and encrypted-backup foundations. It does **not** make this service production-ready by itself: account lifecycle and refresh-token rotation, durable vetting workflow, real/approved model inference, object storage, malware scanning, alert routing, restore drills, and deployment-specific controls still require implementation and verification. Keep diagnosis output advisory and never expose treatment dosages until qualified experts approve region- and product-specific guidance.

## Configuration

Copy `.env.example` to a secret-managed environment. In production set `ENVIRONMENT=production`, a random `JWT_SECRET` of at least 32 characters, a PostgreSQL `DATABASE_URL`, and exact trusted `CORS_ORIGINS`. Never commit credentials or use development defaults in deployment. Terminate TLS at a trusted ingress and restrict database/cache access to private networks.

## Migrations

From `backend/`, install `requirements.txt` and run `alembic upgrade head` during a controlled release step using a migration-capable database identity. The runtime identity should have only the permissions needed by the application. Review migration SQL and take a verified backup before applying schema changes.

## Backups and recovery

Install PostgreSQL client tools and GnuPG on the backup runner. Provide `PGHOST`, `PGDATABASE`, `PGUSER`, `PGPASSWORD` via a protected `.pgpass`/secret store, `BACKUP_DIR` on a separately protected destination, and `BACKUP_GPG_RECIPIENT` for a key whose private half is held separately. Run `backend/scripts/backup-postgres.sh` on a schedule. Configure retention and immutable/off-site replication at the storage provider, alert on failed or stale backups, and perform periodic decrypt-and-restore drills into an isolated environment. A backup is not considered verified until restore is proven.

## CI and operational gates

Pull requests run backend syntax compilation and tests. Protect the default branch with required checks and review. Before deployment add dependency/container scanning, secret scanning, signed/provenance-checked artifacts, environment approvals, database migration review, production alert routing, and incident/rollback exercises. CI success is not a production-readiness certification.
