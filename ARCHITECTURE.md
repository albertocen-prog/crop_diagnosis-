# Crop Diagnosis Architecture

This repository combines a Flutter client with a FastAPI backend for crop disease and pest diagnosis.

## Safety and correctness

- AI output is advisory and must not be presented as definitive diagnosis.
- Treatment records must be approved by qualified agronomic or veterinary experts.
- Dosage and application guidance must include crop, region, formulation, resistance, weather, and regulatory context.
- Add prominent warnings, offline escalation, and professional review options.
- Do not deploy a model until it has been evaluated for accuracy, calibration, bias, and out-of-distribution behavior.
