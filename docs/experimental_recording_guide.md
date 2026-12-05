# Experimental recording guide

1. Assign a new `batch_id` before preparing each independent batch (for example, GL-0001).
2. Enter batch-level details in `formulations.csv`.
3. Add every ingredient as a separate row in `components.csv`; use the same `batch_id`.
4. Add each measurement and replicate as a separate row in `characterization.csv`.
5. Record each stability time point and storage condition in `stability.csv`.
6. Record actual measured values, not target values. Store target values in notes or a future process-parameters table.
7. Record units, methods, instrument settings and deviations.
8. Keep raw instrument exports unchanged. Record the raw file path.
9. Mark data provenance accurately: experimental, literature or simulated.
10. Before analysis, check duplicate IDs, missing units, impossible values and mismatched batch IDs.

## Do not

- Invent missing values or backfill measurements from memory.
- Enter zero to mean not measured.
- Treat repeated DLS readings from one preparation as independent batches.
- Mix different drug-loading calculation definitions.
- upload unpublished or patent-sensitive information to a public repository before institutional clearance.
