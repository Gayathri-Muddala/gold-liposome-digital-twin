"""Load and validate formulation datasets."""
from pathlib import Path
import pandas as pd

FEATURES = [
    "lipid_concentration_mg_ml",
    "gold_precursor_mM",
    "hydration_temperature_c",
    "sonication_time_min",
    "sonication_amplitude_pct",
    "linker_ratio_mol_mol",
]
TARGETS = ["particle_size_nm", "pdi", "zeta_potential_mV"]


def load_dataset(path: str | Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    required = FEATURES + TARGETS + ["data_source"]
    missing = sorted(set(required) - set(df.columns))
    if missing:
        raise ValueError(f"Dataset is missing required columns: {missing}")
    if df[required].isna().any().any():
        raise ValueError("Required model columns contain missing values.")
    if not set(df["data_source"].unique()).issubset({"simulated", "experimental", "literature"}):
        raise ValueError("data_source must be simulated, experimental, or literature.")
    return df
