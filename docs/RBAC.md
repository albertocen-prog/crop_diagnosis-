# Authentication and RBAC

## Roles

- `farmer`: submit images, review own diagnoses, provide feedback
- `agronomist`: submit and review diagnosis/treatment evidence
- `admin`: release approved treatments and manage users
- `auditor`: read-only access to audit records

## Security rules

- Access tokens are short lived; refresh tokens must be rotated and revoked.
- Passwords must use a strong adaptive hash.
- Expert approval and treatment release endpoints require authorization.
- Never expose local filenames or private object-storage URLs.
- Log authentication failures, role changes, vetting approvals, and released treatments.
