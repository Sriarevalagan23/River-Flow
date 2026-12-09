import streamlit as st
import plotly.graph_objects as go
from riverflow.calculations import trapezoidal
from riverflow.data_io import validate_survey

st.title("02 · Cross-Section Geometry")
df = validate_survey(st.session_state.survey)
x = df["Distance (m)"].to_numpy()
d = df["Depth (m)"].to_numpy()
area = trapezoidal(x, d)
width = x[-1] - x[0]
max_depth = d.max()
c1, c2, c3 = st.columns(3)
c1.metric("Cross-sectional area", f"{area:.4f} m²")
c2.metric("Top width", f"{width:.3f} m")
c3.metric("Maximum depth", f"{max_depth:.3f} m")

fig = go.Figure()
fig.add_trace(go.Scatter(x=x, y=-d, mode="lines+markers", fill="tozeroy",
                         line=dict(color="#168AAD", width=3), name="River bed"))
fig.add_hline(y=0, line_dash="dash", line_color="#E09F3E", annotation_text="Water surface")
fig.update_layout(template="plotly_white", height=480,
                  xaxis_title="Distance across river (m)",
                  yaxis_title="Depth below water surface (m)")
st.plotly_chart(fig, use_container_width=True)
st.subheader("Area calculation by individual panels")
panels = []
for i in range(len(x)-1):
    dx = x[i+1] - x[i]
    panel = dx * (d[i] + d[i+1]) / 2
    panels.append({"Panel": f"{i+1}", "From (m)": x[i], "To (m)": x[i+1],
                   "Width (m)": dx, "Mean depth (m)": (d[i]+d[i+1])/2,
                   "Area (m²)": panel})
st.dataframe(panels, use_container_width=True, hide_index=True)
st.caption("Panel areas sum to the composite Trapezoidal Rule estimate.")
