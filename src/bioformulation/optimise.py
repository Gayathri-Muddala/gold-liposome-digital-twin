"""Exploratory candidate ranking using model predictions; not an experimental recipe."""
import numpy as np
import pandas as pd
import joblib
from .data import FEATURES, TARGETS

BOUNDS = {
    "lipid_concentration_mg_ml": (1.0, 12.0),
    "gold_precursor_mM": (0.05, 1.5),
    "hydration_temperature_c": (25.0, 70.0),
    "sonication_time_min": (1.0, 12.0),
    "sonication_amplitude_pct": (10.0, 70.0),
    "linker_ratio_mol_mol": (0.0, 0.5),
}


def rank_candidates(model_path: str = "models/formulation_model.joblib",
                    n_candidates: int = 5000, seed: int = 7) -> pd.DataFrame:
    bundle = joblib.load(model_path)
    model = bundle["model"]
    rng = np.random.default_rng(seed)
    candidates = pd.DataFrame({k: rng.uniform(*BOUNDS[k], n_candidates) for k in FEATURES})
    pred = pd.DataFrame(model.predict(candidates), columns=TARGETS)
    result = pd.concat([candidates, pred], axis=1)
    # Demonstration objective only: favour smaller size and lower PDI, with a moderate absolute zeta magnitude.
    result["screening_score"] = (
        0.55 * (result["particle_size_nm"] / 300.0)
        + 0.35 * (result["pdi"] / 0.5)
        + 0.10 * (abs(result["zeta_potential_mV"]) / 40.0)
    )
    return result.sort_values("screening_score").reset_index(drop=True)


if __name__ == "__main__":
    print(rank_candidates().head(10).to_string(index=False))
