# BioFormulation Digital Twin

**An Experimental Data-Driven Digital Twin for Predictive Modelling and Optimisation of Nanomedicine Formulations**

A research software project to connect formulation/process parameters with measured nanocarrier attributes, build predictive models, screen candidate conditions and progressively incorporate experimental feedback.

> **Current status: prototype.** The first implementation uses explicitly labelled synthetic demonstration data. It is not an experimentally validated digital twin and must not be used to select real laboratory formulations or make manufacturing, clinical or safety decisions.

## Project goals

1. Maintain structured, traceable formulation and characterization data.
2. Explore relationships between process inputs and critical quality attributes (CQAs).
3. Train and validate baseline machine-learning models.
4. Rank candidate conditions against transparent, configurable objectives.
5. Provide an interactive Streamlit interface.
6. Later connect approved experimental results and update the model using a scientifically appropriate validation strategy.

## Current prototype

| Module | Status |
|---|---|
| Synthetic data generator | Implemented |
| Dataset schema and provenance checks | Implemented |
| Random Forest multi-output regression | Implemented |
| Hold-out evaluation (MAE, RMSE, R²) | Implemented |
| Candidate screening/ranking | Demonstration only |
| Streamlit prediction interface | Implemented |
| Automated test workflow | Implemented |
| Experimental data ingestion and batch-aware validation | Planned |
| Prediction uncertainty/applicability domain | Planned |
| Prospective experimental feedback loop | Planned |

## Repository structure

```text
.
├── app.py
├── data/
│   ├── processed/
│   ├── raw/
│   ├── synthetic/             # generated locally; do not commit sensitive data
│   └── templates/
├── docs/
│   ├── data_dictionary.md
│   ├── experimental_recording_guide.md
│   └── model_card.md
├── models/                    # trained model files; generated locally
├── results/                   # metrics and reports; generated locally
├── scripts/
│   ├── generate_data.py
│   └── train_model.py
├── src/
│   └── bioformulation/
│       ├── data.py
│       ├── model.py
│       ├── optimise.py
│       ├── predict.py
│       └── synthetic.py
├── tests/
└── requirements.txt
```

## Run it in a local Python environment

Clone the repository, then run:

```bash
python -m venv .venv
source .venv/bin/activate       # macOS/Linux
# .venv\\Scripts\\activate    # Windows PowerShell

pip install -r requirements.txt
pip install -e .
python scripts/generate_data.py
python scripts/train_model.py
streamlit run app.py
```

If you do not install the package in editable mode, use `PYTHONPATH=src python scripts/generate_data.py` and `PYTHONPATH=src python scripts/train_model.py` on macOS/Linux. On Windows, set the `PYTHONPATH` environment variable to the repository's `src` folder.

## Model inputs and outputs

**Inputs (features):**
- Lipid concentration (mg/mL)
- Gold precursor concentration (mM)
- Hydration temperature (°C)
- Sonication time (min)
- Sonication amplitude (%)
- Linker-to-lipid ratio (mol/mol)

**Predicted outputs:**
- Hydrodynamic particle size (nm)
- Polydispersity index (PDI)
- Zeta potential (mV)

These are example variables for a software prototype. Before using real data, confirm that every feature is consistently defined, measured and relevant to the formulation system under study. Sonication amplitude is not interchangeable with delivered energy.

## Data provenance and research integrity

The synthetic generator encodes arbitrary mathematical relationships for testing the code. It does not represent measured behaviour of gold-coated liposomes or any other real formulation.

Every dataset must identify its provenance as `simulated`, `experimental` or `literature`. Never relabel simulated data as experimental. Keep original instrument exports unchanged and document cleaning steps.

**Do not upload unpublished, confidential, identifiable or potentially patentable laboratory data, formulations, protocols or raw instrument files to this public repository without written approval from the PI and the relevant institutional/project authority.** Use synthetic data until data-use and IP permissions are confirmed.

## Validation principles

The initial random train/test split is only a software demonstration. For experimental work, split by independent batch (and, where appropriate, by preparation date or study) so technical replicates or closely related records do not leak across training and test sets. Report uncertainty, applicability domain, baseline comparisons and prospective validation. Do not describe model fit to synthetic data as evidence of experimental predictive accuracy.

## Roadmap

- [x] Establish repository and data schemas
- [x] Generate reproducible synthetic demonstration data
- [x] Train and evaluate a baseline regression model
- [x] Build prediction and candidate-screening prototype
- [x] Add Streamlit interface and automated tests
- [ ] Add robust experimental CSV ingestion and schema validation
- [ ] Add grouped/batch-aware cross-validation
- [ ] Add uncertainty estimates and applicability-domain checks
- [ ] Add Pareto-based multi-objective optimisation with explicit constraints
- [ ] Add experimental feedback and model-version tracking
- [ ] Validate prospective predictions against approved independent batches

## Citation and collaboration

This repository is a work in progress. If you use or adapt the code, cite the repository version/commit and contact the repository maintainer regarding collaboration. A publication should describe the actual implemented methods and validation evidence, not the intended roadmap.
