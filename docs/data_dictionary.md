# Module 1 — Data dictionary

## Relational structure

The primary key is `batch_id`, assigned once per independently prepared formulation batch. It links the formulation record to all component, characterisation and stability records.

| File | Record level | Key |
|---|---|---|
| formulations.csv | One row per batch | batch_id |
| components.csv | One row per ingredient per batch | component_record_id; batch_id is foreign key |
| characterization.csv | One row per measurement/replicate | measurement_id; batch_id is foreign key |
| stability.csv | One row per batch-condition-timepoint | stability_record_id; batch_id is foreign key |

## Core conventions

- Dates: ISO 8601, `YYYY-MM-DD`.
- Decimal separator: period (`.`).
- Missing values: empty cell, never zero. Explain missingness in `notes` or `data_quality`.
- Percentages: store as 0–100, not 0–1.
- Temperature: °C.
- Size and pore diameter: nm.
- Concentrations: retain the unit in the associated unit column or use the fixed unit in the column name.
- Each CSV must use one header row and UTF-8 encoding.
- `data_source`: use `experimental`, `literature` or `simulated`.
- `replicate_type`: use `independent_batch` or `technical` where applicable.

## formulations.csv

| Field | Definition |
|---|---|
| batch_id | Unique identifier, e.g. GL-0001. Never reuse. |
| formulation_code | Short formulation design code. |
| preparation_date | Date the batch was prepared. |
| batch_volume_ml | Actual volume prepared. |
| final_volume_ml | Final volume after all additions. |
| preparation_protocol_version | Version or identifier of the SOP followed. |
| operator_code | Coded operator identifier; avoid unnecessary personal data. |
| data_source | Experimental, literature or simulated. |
| replicate_type | Independent batch or technical replicate. |
| lipid_total_concentration_mg_ml | Total lipid concentration in final formulation. |
| gold_concentration_mg_ml | Measured or calculated final gold concentration; state basis in notes. |
| peptide_concentration_mg_ml | Final peptide concentration, if applicable. |
| drug_total_input_mg | Total drug added; record individual drugs in notes or extend schema for multiple drugs. |
| drug_names | Drug names, separated by semicolon if multiple. |
| hydration_temperature_c | Hydration temperature. |
| sonication_energy_j_ml | Delivered sonication energy normalized to sample volume, if instrument provides it. Do not substitute amplitude for energy. |
| extrusion_pore_size_nm | Membrane pore size; blank if not used. |
| gold_deposition_method | Controlled method/SOP identifier. |
| gold_deposition_time_min | Gold deposition duration. |
| final_particle_size_nm | Reported mean hydrodynamic diameter; use characterisation table for replicate-level data. |
| particle_size_sd_nm | Standard deviation for the reported size summary. |
| pdi | Polydispersity index; dimensionless. |
| zeta_potential_mv | Zeta potential in mV. |
| encapsulation_efficiency_pct | Encapsulated drug mass divided by initial drug mass × 100. Define separation/quantification method. |
| drug_loading_pct | Encapsulated drug mass divided by the defined nanoparticle mass basis × 100. State mass basis and calculation in notes. |
| appearance | Visual observation. |
| storage_condition | Storage medium, container and temperature summary. |
| notes | Deviations, assumptions and contextual details. |

## components.csv

One row per ingredient added to a batch. Record the actual material, amount and phase of addition. `component_role` may include lipid, cholesterol, linker, peptide, gold precursor, reducing agent, stabilizer, drug, buffer or other. Use consistent names and do not silently combine chemically distinct materials.

## characterization.csv

One row per measurement. Use separate rows for technical replicates and time points. Recommended parameter names include particle_size, pdi, zeta_potential, gold_content, optical_absorbance, photothermal_temperature, drug_content and release_fraction. For drug release, also record medium, temperature, sampling time and irradiation condition in notes or a future dedicated release table.

## stability.csv

One row per batch, storage condition and time point. Record the actual time point and condition. A stability conclusion must be based on predefined acceptance criteria; do not label a batch stable merely because no visible change was noticed.

## Important calculation definitions

**Encapsulation efficiency (EE%):**

EE% = (mass of drug encapsulated / mass of drug initially added) × 100

**Drug loading (DL%):**

DL% = (mass of encapsulated drug / mass of drug-loaded nanoparticles recovered) × 100

State whether the nanoparticle mass denominator includes gold, lipid, ligand and other retained excipients. Different definitions cannot be compared without harmonisation.

## Quality and provenance

Keep original instrument files in a controlled raw-data location and record their relative path in `raw_file_path`. Do not upload large raw files or confidential data without checking institutional data policy. Corrections should be traceable; retain original values and document any transformation in code.
