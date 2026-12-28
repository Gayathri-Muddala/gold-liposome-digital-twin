"""Streamlit interface for the BioFormulation Digital Twin prototype."""
import streamlit as st
from src.bioformulation.predict import predict
from src.bioformulation.optimise import rank_candidates

st.set_page_config(page_title="BioFormulation Digital Twin", page_icon="🧪", layout="wide")
st.title("BioFormulation Digital Twin")
st.caption("Research prototype • synthetic demonstration model • not for clinical or manufacturing decisions")
st.warning("This version is trained on synthetic data. Predictions are illustrative and must not guide laboratory preparation.")

st.subheader("1. Formulation input")
col1, col2, col3 = st.columns(3)
with col1:
    lipid = st.number_input("Lipid concentration (mg/mL)", 1.0, 12.0, 5.0)
    gold = st.number_input("Gold precursor (mM)", 0.05, 1.5, 0.5)
with col2:
    temp = st.number_input("Hydration temperature (°C)", 25.0, 70.0, 50.0)
    son_time = st.number_input("Sonication time (min)", 1.0, 12.0, 5.0)
with col3:
    amplitude = st.number_input("Sonication amplitude (%)", 10.0, 70.0, 30.0)
    linker = st.number_input("Linker ratio (mol/mol)", 0.0, 0.5, 0.2)

if st.button("Predict formulation properties", type="primary"):
    values = {
        "lipid_concentration_mg_ml": lipid,
        "gold_precursor_mM": gold,
        "hydration_temperature_c": temp,
        "sonication_time_min": son_time,
        "sonication_amplitude_pct": amplitude,
        "linker_ratio_mol_mol": linker,
    }
    try:
        result = predict(values)
        a, b, c = st.columns(3)
        a.metric("Predicted particle size", f"{result['particle_size_nm']:.1f} nm")
        b.metric("Predicted PDI", f"{result['pdi']:.3f}")
        c.metric("Predicted zeta potential", f"{result['zeta_potential_mV']:.1f} mV")
    except FileNotFoundError:
        st.error("Model not found. Generate synthetic data and train the model first; see README.")

st.divider()
st.subheader("2. Exploratory candidate ranking")
st.write("Ranks randomly sampled candidates using a simple, user-defined screening score. This is not a validated optimum.")
if st.button("Rank 20 candidate conditions"):
    try:
        st.dataframe(rank_candidates().head(20), use_container_width=True)
    except FileNotFoundError:
        st.error("Model not found. Train the model first; see README.")
