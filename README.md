# Crop Diagnosis MVP

Flutter + FastAPI crop disease and pest diagnosis platform for Android and iOS.

## Structure

- `flutter_app/` — Flutter mobile application
- `backend/` — FastAPI API and authentication
- `ml/` — model training and inference
- `database/` — PostgreSQL migrations and seed data
- `storage/` — object-storage configuration and upload policies
- `infrastructure/` — Docker and deployment configuration
- `docs/` — architecture and API documentation

## Safety

The AI model identifies likely crop issues. Treatment products and pesticide dosages must come only from a vetted, region-specific, label-linked database and must be reviewed by qualified agricultural authorities.
