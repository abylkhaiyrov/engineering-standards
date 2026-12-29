# AI and ML

## Data

- Validate schema, ranges, missing values and duplicates before training or inference.
- Prevent leakage: split before fitting any transform; split by time or entity when records are related; keep test data untouched until final evaluation.
- Version datasets and record their origin and permitted use.

## Reproducibility

- Set seeds; pin dependencies, model versions and configuration.
- Log code version, data version, parameters and metrics for each run.
- Use the same preprocessing in training and serving.

## Evaluation

- Define metric thresholds and a baseline before training. Fail the pipeline below them.
- Report metrics per relevant segment, not only the average.

## LLM features

- Keep prompts versioned and reviewable.
- Run evals on a fixed set, including adversarial and injection cases, before changing a prompt or model.
- Judge non-deterministic output by properties or pass rates, not exact strings.
- Set timeouts, token and cost limits, and a fallback for failures and refusals.
- Treat model output as untrusted. See [security.md](security.md).

## End-to-end

From input data to prediction: run validation, preprocessing, inference and postprocessing on a fixed sample and assert outputs, metric thresholds and behavior on invalid data.
