from src.bioformulation.synthetic import generate_synthetic_data
from src.bioformulation.data import FEATURES, TARGETS


def test_synthetic_data_schema_and_provenance():
    df = generate_synthetic_data(100)
    assert set(FEATURES + TARGETS + ["data_source"]).issubset(df.columns)
    assert set(df["data_source"]) == {"simulated"}
    assert len(df) == 100
