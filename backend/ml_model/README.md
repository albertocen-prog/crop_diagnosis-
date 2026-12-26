# ML model and dataset conventions

- Store model binaries in object storage or a model registry, never unreviewed source branches.
- Every model artifact must include its model version, training data version, supported crops, and evaluation metrics.
- Support confidence calibration and explicit unknown/out-of-distribution handling.
- Record model and dataset versions with every prediction.
- Require human expert review before a treatment is marked approved.
- Never recommend a dosage that has not been verified for the crop, pest/disease, region, and product formulation.
