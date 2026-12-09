import streamlit as st
import pandas as pd
import plotly.express as px
from riverflow.calculations import trapezoidal
from riverflow.data_io import read_table, validate_hydrograph

st.title("05 · Flood Hydrograph & Volume")
st.write("Estimate flood volume by integrating discharge over time. Time is measured in hours and converted to seconds.")
sample = pd.DataFrame({"Time (hours)": [0,1,2,3,4,5],
                       "Discharge (m3/s)": [12,25,38,31,20,13]})
if "hydrograph" not in st.session_state:
    st.session_state.hydrograph = sample

upload = st.file_uploader("Upload hydrograph CSV/Excel", type=["csv","xlsx","xls"], key="hydro_upload")
if upload:
    try:
        incoming = read_table(upload)
        st.session_state.hydrograph = validate_hydrograph(incoming)
        st.success("Hydrograph uploaded and validated.")
    except Exception as e:
        st.error(str(e))

edited = st.data_editor(st.session_state.hydrograph, num_rows="dynamic", use_container_width=True, key="hydro_editor")
if st.button("Validate and save hydrograph", type="primary"):
    try:
        st.session_state.hydrograph = validate_hydrograph(edited)
        st.success("Hydrograph saved.")
    except Exception as e:
        st.error(str(e))

try:
    df = validate_hydrograph(st.session_state.hydrograph)
    t_hours = df["Time (hours)"].to_numpy()
    q = df["Discharge (m3/s)"].to_numpy()
    volume_m3 = trapezoidal(t_hours * 3600, q)
    peak_idx = q.argmax()
    a,b,c = st.columns(3)
    a.metric("Total flood volume", f"{volume_m3:,.2f} m³")
    b.metric("Peak discharge", f"{q[peak_idx]:.3f} m³/s")
    c.metric("Peak time", f"{t_hours[peak_idx]:.2f} hours")
    fig = px.area(df, x="Time (hours)", y="Discharge (m3/s)", title="Discharge hydrograph")
    fig.update_layout(template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)
    st.caption("The area under the discharge-time curve is the estimated volume. The trapezoidal method supports irregular time intervals.")
    st.download_button("Download hydrograph CSV", df.to_csv(index=False).encode(), "river_hydrograph.csv", "text/csv")
except Exception as e:
    st.error(str(e))
