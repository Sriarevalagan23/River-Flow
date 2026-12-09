import streamlit as st
import pandas as pd
from riverflow.data_io import read_table, validate_survey

st.title("01 · Survey Data")
st.write("Enter measurements manually or upload a CSV/Excel survey file.")

st.subheader("Upload field survey")
uploaded = st.file_uploader("Choose CSV or Excel file", type=["csv", "xlsx", "xls"])
if uploaded:
    try:
        incoming = read_table(uploaded)
        checked = validate_survey(incoming)
        st.session_state.survey = checked
        st.success(f"Imported and validated {len(checked)} survey stations.")
    except Exception as e:
        st.error(str(e))

st.divider()
st.subheader("Manual survey editor")
st.caption("Required columns: Distance (m), Depth (m), Velocity (m/s). Include both water-edge points with zero depth.")
edited = st.data_editor(st.session_state.survey, num_rows="dynamic", use_container_width=True, key="survey_editor")
if st.button("Validate and save survey", type="primary"):
    try:
        st.session_state.survey = validate_survey(edited)
        st.success("Survey dataset validated and saved for all analysis pages.")
    except Exception as e:
        st.error(str(e))

st.download_button("Download current survey CSV",
                   st.session_state.survey.to_csv(index=False).encode("utf-8"),
                   "river_survey.csv", "text/csv")
st.info("Simpson's rules require equally spaced stations. The Trapezoidal Rule supports unequal station spacing.")
