import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from riverflow.calculations import trapezoidal
from riverflow.data_io import validate_survey

st.title("06 · Water-Level Scenario Simulation")
st.warning("This is a simplified cross-section sensitivity scenario, not a hydraulic flood model. It does not calculate water-surface slope, roughness, backwater, floodplain routing or inundation extent.")
df = validate_survey(st.session_state.survey)
x = df["Distance (m)"].to_numpy()
depth = df["Depth (m)"].to_numpy()
velocity = df["Velocity (m/s)"].to_numpy()

rise = st.slider("Hypothetical water-level rise (m)", 0.0, 3.0, 0.5, 0.1)
velocity_factor = st.slider("Velocity multiplier", 0.5, 2.0, 1.0, 0.05)
scenario_depth = depth + rise
scenario_area = trapezoidal(x, scenario_depth)
scenario_q = trapezoidal(x, scenario_depth * velocity * velocity_factor)
base_area = trapezoidal(x, depth)
base_q = trapezoidal(x, depth * velocity)

a,b,c = st.columns(3)
a.metric("Scenario area", f"{scenario_area:.3f} m²", f"{scenario_area-base_area:+.3f} m²")
b.metric("Scenario discharge", f"{scenario_q:.3f} m³/s", f"{scenario_q-base_q:+.3f} m³/s")
c.metric("Scenario velocity factor", f"{velocity_factor:.2f}×")

fig = go.Figure()
fig.add_trace(go.Scatter(x=x, y=-depth, mode="lines+markers", name="Current bed/water profile"))
fig.add_trace(go.Scatter(x=x, y=-scenario_depth, mode="lines+markers", fill="tonexty", name="Hypothetical deeper water"))
fig.update_layout(template="plotly_white", xaxis_title="Distance (m)", yaxis_title="Relative elevation (m)")
st.plotly_chart(fig, use_container_width=True)
st.write("**Scenario assumptions:** the existing channel profile is held fixed, the water depth is increased by the selected amount at each station, and the velocity field is scaled uniformly. Actual flood hydraulics require additional physical parameters and modelling.")
