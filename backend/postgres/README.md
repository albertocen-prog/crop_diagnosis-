# PostgreSQL database setup

Alembic migrations live in `backend/alembic/`.

Required core tables:

- `users` and `roles`
- `diagnoses` and `diagnosis_candidates`
- `expert_reviews` and `feedback`
- `crops`, `pests`, `diseases`, and `symptoms`
- `treatments`, `treatment_rules`, and `vetting_records`
- `model_versions`, `dataset_versions`, and `predictions`
- `audit_events`
