import streamlit as st
import pandas as pd
from riverflow.calculations import trapezoidal, available_method_results
from riverflow.data_io import validate_survey, validate_hydrograph
from riverflow.reporting import build_pdf

st.title("07 · Engineering Reports")
survey = validate_survey(st.session_state.survey)
hydro = validate_hydrograph(st.session_state.hydrograph)
x = survey["Distance (m)"].to_numpy()
depth = survey["Depth (m)"].to_numpy()
velocity = survey["Velocity (m/s)"].to_numpy()
area = trapezoidal(x, depth)
discharge = trapezoidal(x, depth * velocity)
volume = trapezoidal(hydro["Time (hours)"].to_numpy()*3600,
                     hydro["Discharge (m3/s)"].to_numpy())

method_results = available_method_results(x, depth)
rows = [
    ["Cross-sectional area", f"{area:.5f}", "m²"],
    ["River discharge (Trapezoidal)", f"{discharge:.5f}", "m³/s"],
    ["Flood volume (hydrograph)", f"{volume:.3f}", "m³"],
]
for method, result in method_results.items():
    rows.append([method, f"{result:.5f}" if not isinstance(result, str) else "Not applicable", "m²"])

st.subheader("Report preview")
st.dataframe(pd.DataFrame(rows, columns=["Parameter","Value","Unit"]), use_container_width=True, hide_index=True)
pdf = build_pdf("RiverFlow Engineering Report", rows, survey, hydro)
st.download_button("Generate and download PDF report", pdf.getvalue(),
                   "RiverFlow_Engineering_Report.pdf", "application/pdf", type="primary")
st.download_button("Download survey CSV", survey.to_csv(index=False).encode(),
                   "RiverFlow_Survey.csv", "text/csv")
st.download_button("Download hydrograph CSV", hydro.to_csv(index=False).encode(),
                   "RiverFlow_Hydrograph.csv", "text/csv")
