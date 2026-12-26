# Model registry

Models must be registered before deployment.

Required record fields:

- Name and immutable version
- Training and evaluation dataset versions
- Artifact checksum and private storage URI
- Supported crops, regions, and classes
- Accuracy, precision, recall, F1, calibration, and out-of-distribution metrics
- Training configuration and hyperparameters
- Model/data card links
- Candidate, approved, retired, or blocked status
- Reviewer and approval timestamp

Only models in `approved` status may be used for production inference.
