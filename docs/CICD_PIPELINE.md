# CI/CD pipeline

Run in pull requests and deployments:

1. Formatter, linter, and type/static checks
2. Unit and integration tests
3. Flutter test and build checks
4. FastAPI test suite and Alembic migration checks
5. Dependency and secret scanning
6. Container vulnerability scan
7. Model schema and artifact validation
8. API contract and backward-compatibility checks
9. Staging smoke tests
10. Manual approval for production and treatment release

Keep separate credentials and resources for development, staging, and production.
