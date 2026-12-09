import streamlit as st
import plotly.graph_objects as go
from riverflow.calculations import integrate, discharge_profile, available_method_results
from riverflow.data_io import validate_survey

st.title("04 · River Discharge Analysis")
st.write("Discharge is estimated by integrating depth multiplied by depth-averaged velocity across the channel.")
df = validate_survey(st.session_state.survey)
x = df["Distance (m)"].to_numpy()
d = df["Depth (m)"].to_numpy()
v = df["Velocity (m/s)"].to_numpy()
unit_flow = discharge_profile(d, v)

method = st.selectbox("Integration method", ["Trapezoidal Rule", "Simpson's 1/3 Rule", "Simpson's 3/8 Rule"])
try:
    q = integrate(method, x, unit_flow)
    st.metric("Estimated river discharge", f"{q:.5f} m³/s")
    st.success(f"Calculated using {method}.")
except ValueError as e:
    q = None
    st.error(str(e))

fig = go.Figure()
fig.add_trace(go.Scatter(x=x, y=unit_flow, mode="lines+markers", fill="tozeroy", name="Depth × velocity"))
fig.update_layout(template="plotly_white", xaxis_title="Distance (m)",
                  yaxis_title="Unit discharge contribution d × v (m²/s)",
                  title="Discharge contribution across river width")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Station-wise measurements")
display = df.copy()
display["Depth × velocity (m²/s)"] = unit_flow
st.dataframe(display, use_container_width=True, hide_index=True)

st.subheader("Compare all valid methods")
for name, value in available_method_results(x, unit_flow).items():
    if isinstance(value, str):
        st.write(f"**{name}:** Not applicable — {value}")
    else:
        st.write(f"**{name}:** {value:.5f} m³/s")
st.caption("The velocity entered at each station should represent the depth-averaged velocity for that vertical. A surface-float speed alone is not necessarily a depth-averaged velocity.")
