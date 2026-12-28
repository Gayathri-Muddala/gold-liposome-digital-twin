# Model card — baseline synthetic model

## Intended use

Software-development demonstration of a formulation-to-property machine-learning workflow.

## Not intended for

- Selecting real laboratory formulations.
- Clinical, regulatory, safety or manufacturing decisions.
- Claiming experimental performance or generalisation to real nanocarriers.

## Data

The included generator creates synthetic data from predefined mathematical relationships plus random noise. These records are not measurements, literature observations or evidence about a real formulation system.

## Model

A scikit-learn Random Forest multi-output regressor predicts particle size, PDI and zeta potential from six process/formulation inputs.

## Evaluation

A reproducible random hold-out split is used for the demonstration. The resulting metrics measure recovery of the synthetic generator's relationships only. They do not estimate real-world predictive performance.

## Limitations and next steps

- Replace synthetic records with institutionally approved, traceable experimental data.
- Use batch-aware or time-aware validation to avoid leakage between related measurements.
- Quantify prediction uncertainty and assess applicability domain.
- Compare against simple baselines and alternative models.
- Predefine optimisation objectives and constraints with domain experts.
- Validate prospective predictions experimentally before describing the system as an experimentally validated digital twin.
