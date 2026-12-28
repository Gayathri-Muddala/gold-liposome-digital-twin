"""Generate clearly labelled synthetic data for software development only."""
from pathlib import Path
import numpy as np
import pandas as pd
from .data import FEATURES, TARGETS


def generate_synthetic_data(n_samples: int = 800, seed: int = 42) -> pd.DataFrame:
    if n_samples < 50:
        raise ValueError("Use at least 50 rows for a useful demonstration dataset.")
    rng = np.random.default_rng(seed)
    lipid = rng.uniform(1.0, 12.0, n_samples)
    gold = rng.uniform(0.05, 1.5, n_samples)
    temp = rng.uniform(25, 70, n_samples)
    son_time = rng.uniform(1, 12, n_samples)
    amplitude = rng.uniform(10, 70, n_samples)
    linker = rng.uniform(0.0, 0.5, n_samples)

    size = (95 + 7.2 * lipid + 34 * gold - 0.72 * temp - 2.8 * son_time
            - 0.42 * amplitude + 28 * linker + 0.9 * lipid * gold
            + rng.normal(0, 10, n_samples))
    pdi = (0.12 + 0.009 * lipid + 0.055 * gold - 0.0012 * son_time
           + 0.0008 * amplitude + 0.035 * linker
           + rng.normal(0, 0.025, n_samples))
    zeta = (-8 - 1.4 * linker - 0.7 * lipid + 0.35 * gold
            + 0.025 * temp + rng.normal(0, 2.5, n_samples))

    df = pd.DataFrame({
        "lipid_concentration_mg_ml": lipid,
        "gold_precursor_mM": gold,
        "hydration_temperature_c": temp,
        "sonication_time_min": son_time,
        "sonication_amplitude_pct": amplitude,
        "linker_ratio_mol_mol": linker,
        "particle_size_nm": np.clip(size, 50, None),
        "pdi": np.clip(pdi, 0.05, 0.8),
        "zeta_potential_mV": zeta,
        "data_source": "simulated",
    })
    return df


def save_synthetic_data(output: str | Path = "data/synthetic/synthetic_formulation_data.csv",
                        n_samples: int = 800, seed: int = 42) -> Path:
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    generate_synthetic_data(n_samples=n_samples, seed=seed).to_csv(path, index=False)
    return path


if __name__ == "__main__":
    saved = save_synthetic_data()
    print(f"Saved synthetic demonstration data to {saved}")
