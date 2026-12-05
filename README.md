# Gold-Liposome Digital Twin

**Project title:** An Experimental Feedback-Controlled Digital Twin for Reproducible and Scalable Manufacturing of CTAB-Free Gold-Coated Liposomal Nanocarriers with Tunable Surface Architecture and Photothermal Drug Release.

## Module 1 — Formulation Digital Database

This repository will hold a traceable, modelling-ready record of formulation batches, their components, characterisation measurements and stability observations.

### Data model

- `formulations.csv`: one row per independently prepared batch.
- `components.csv`: one row per component used in a batch.
- `characterization.csv`: one row per measurement or replicate.
- `stability.csv`: one row per batch, storage condition and time point.

All tables link through `batch_id`. Keep raw instrument exports separately and never overwrite original measurements.

### Data integrity rules

1. Use a unique, permanent `batch_id` for every independently prepared batch.
2. Do not enter zero for an unmeasured value. Leave it blank and record why in notes or a data-quality field.
3. Store numeric values with units in separate columns; use the units defined in `docs/data_dictionary.md`.
4. Distinguish technical replicates from independent batch replicates.
5. Record method, instrument, measurement conditions and date.
6. Label every record as `experimental`, `literature` or `simulated`.
7. Preserve raw data; cleaned or derived values belong in a separate processed dataset.
8. Do not commit confidential, unpublished, identifiable, or potentially patentable information until institutional approval.

### Getting started

Use the CSV files in `data/templates/` as the recording templates. See [the data dictionary](docs/data_dictionary.md) before entering data.

Python will be used for database validation and analysis. R can be used later for statistical analysis and visualisation.

### Current status

- [x] Repository initialized
- [x] Module 1 data schemas drafted
- [ ] Populate templates using verified experimental records
- [ ] Implement Python validation
- [ ] Generate quality-control summaries and modelling-ready exports

**Important:** The templates contain headers only. They do not contain experimental results.
