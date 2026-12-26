# Feedback framework

The feedback framework allows a signed-in user or expert to submit feedback about a diagnosis.

## API

- `POST /api/v1/feedback` — submit feedback; requires authentication.
- `GET /api/v1/feedback/{feedback_id}` — view feedback; requires agronomist, admin, or auditor role.
- `POST /api/v1/feedback/{feedback_id}/review` — approve or reject feedback; requires agronomist or admin role.
- `POST /api/v1/feedback-training/candidate` — register approved IDs for curation; requires agronomist or admin role.

## Workflow

1. User submits feedback.
2. Record enters `pending` status and is stored in PostgreSQL.
3. An agronomist or admin reviews and approves or rejects it.
4. Approved feedback can be de-identified and curated.
5. A dataset/model candidate is created only after provenance and review checks.

No feedback record is automatically used for training. Run the database migration before starting the API:

```bash
cd backend
alembic upgrade head
```
