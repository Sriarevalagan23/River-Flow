import streamlit as st
import pandas as pd
import plotly.express as px
from riverflow.calculations import available_method_results, percent_difference
from riverflow.data_io import validate_survey

st.title("03 · Numerical Methods Laboratory")
st.write("Apply and compare composite numerical integration methods to the measured depth profile.")
df = validate_survey(st.session_state.survey)
x = df["Distance (m)"].to_numpy()
y = df["Depth (m)"].to_numpy()
results = available_method_results(x, y)
rows = []
for method, value in results.items():
    if isinstance(value, str):
        rows.append({"Method": method, "Area (m²)": None, "Status": value})
    else:
        rows.append({"Method": method, "Area (m²)": value, "Status": "Calculated"})
comparison = pd.DataFrame(rows)
st.dataframe(comparison, use_container_width=True, hide_index=True)
valid = comparison.dropna(subset=["Area (m²)"])
if not valid.empty:
    fig = px.bar(valid, x="Method", y="Area (m²)", text_auto=".4f",
                 title="Cross-sectional area by numerical method")
    fig.update_layout(template="plotly_white")
    st.plotly_chart(fig, use_container_width=True)

st.subheader("Optional reference-based error analysis")
reference = st.number_input("Enter an independently known/reference area (m²)", min_value=0.0, value=0.0, step=0.1)
if reference > 0:
    err_rows = []
    for method, value in results.items():
        if not isinstance(value, str):
            err_rows.append({"Method": method, "Absolute error (m²)": abs(reference-value),
                             "Relative error (%)": percent_difference(value, reference)})
    st.dataframe(pd.DataFrame(err_rows), use_container_width=True, hide_index=True)
else:
    st.info("Enter a reference area only if you have an independently established value. The software does not assume one numerical method is exact.")

st.subheader("Method requirements")
st.markdown("""
| Method | Spacing | Interval requirement |
|---|---|---|
| Trapezoidal | Equal or unequal | At least 1 |
| Simpson's 1/3 | Equal | Even number |
| Simpson's 3/8 | Equal | Multiple of 3 |
""")
