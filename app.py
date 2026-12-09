import streamlit as st
import pandas as pd
from riverflow.data_io import validate_survey

st.set_page_config(page_title="RiverFlow | Engineering Suite", page_icon="🌊", layout="wide")

st.markdown("""
<style>
.block-container {padding-top: 1.6rem; padding-bottom: 2rem;}
[data-testid="stMetric"] {background: #F1F6FA; border: 1px solid #DCE6EF; padding: 14px; border-radius: 12px;}
[data-testid="stSidebar"] {background: #F4F7FA;}
</style>
""", unsafe_allow_html=True)

st.title("🌊 RiverFlow")
st.caption("RIVER ENGINEERING ANALYSIS SUITE  |  Numerical Methods Capstone")

default = pd.DataFrame({
    "Distance (m)": [0, 2, 4, 6, 8, 10, 12],
    "Depth (m)": [0, 1.5, 2.5, 3.0, 2.5, 1.5, 0],
    "Velocity (m/s)": [1.0, 1.2, 1.5, 1.7, 1.5, 1.2, 1.0],
})
if "survey" not in st.session_state:
    st.session_state.survey = default
if "hydrograph" not in st.session_state:
    st.session_state.hydrograph = pd.DataFrame({
        "Time (hours)": [0, 1, 2, 3, 4, 5],
        "Discharge (m3/s)": [12, 25, 38, 31, 20, 13],
    })

try:
    survey = validate_survey(st.session_state.survey)
except Exception:
    survey = default.copy()
    st.session_state.survey = survey

from riverflow.calculations import trapezoidal
x = survey["Distance (m)"].to_numpy()
d = survey["Depth (m)"].to_numpy()
v = survey["Velocity (m/s)"].to_numpy()
area = trapezoidal(x, d)
discharge = trapezoidal(x, d * v)

with st.sidebar:
    st.markdown("## 🌊 RIVERFLOW")
    st.caption("Engineering analysis platform")
    st.divider()
    st.markdown("**PROJECT WORKSPACE**")
    st.info("Use the pages below to enter survey data, compare numerical methods and estimate flood volume.")
    st.markdown("**Current dataset**")
    st.metric("Survey stations", len(survey))
    st.metric("River width", f"{x[-1]-x[0]:.1f} m")
    st.divider()
    st.caption("Mathematics Capstone · Numerical Integration")

st.header("Engineering Overview")
st.write("Analyze a river cross-section from field survey measurements and estimate discharge and flood volume.")

c1, c2, c3, c4 = st.columns(4)
c1.metric("River width", f"{x[-1]-x[0]:.2f} m")
c2.metric("Cross-sectional area", f"{area:.3f} m²")
c3.metric("Estimated discharge", f"{discharge:.3f} m³/s")
c4.metric("Survey stations", str(len(survey)))

left, right = st.columns([1.5, 1])
with left:
    st.subheader("River cross-section")
    import plotly.graph_objects as go
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=-d, mode="lines+markers", fill="tozeroy",
                             line=dict(width=3, color="#168AAD"), name="River bed"))
    fig.add_hline(y=0, line_dash="dash", line_color="#E09F3E", annotation_text="Water surface")
    fig.update_layout(height=360, xaxis_title="Distance across river (m)",
                      yaxis_title="Elevation relative to water surface (m)",
                      template="plotly_white", margin=dict(l=10,r=10,t=20,b=10))
    st.plotly_chart(fig, use_container_width=True)
with right:
    st.subheader("Quick navigation")
    st.markdown("""
    - **Survey Data:** manual entry and CSV/Excel import
    - **Cross-Section:** area profile and geometry
    - **Numerical Methods:** Trapezoidal and Simpson comparisons
    - **Discharge:** station-wise velocity-area method
    - **Flood Analysis:** hydrograph integration
    - **Simulation:** hypothetical water-level scenarios
    - **Reports:** downloadable PDF and CSV
    """)
    st.warning("Use measured, quality-controlled field data for any real engineering interpretation.")

st.subheader("Current survey measurements")
st.dataframe(survey, use_container_width=True, hide_index=True)
st.caption("Navigate using the multipage menu in the left sidebar.")
