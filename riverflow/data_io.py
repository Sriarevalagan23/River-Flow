"""Input parsing and validation."""
import pandas as pd
import numpy as np

SURVEY_COLUMNS = ["Distance (m)", "Depth (m)", "Velocity (m/s)"]
HYDRO_COLUMNS = ["Time (hours)", "Discharge (m3/s)"]


def read_table(uploaded_file):
    name = uploaded_file.name.lower()
    if name.endswith(".csv"):
        return pd.read_csv(uploaded_file)
    if name.endswith((".xlsx", ".xls")):
        return pd.read_excel(uploaded_file)
    raise ValueError("Upload a CSV or Excel file.")


def validate_survey(df):
    missing = [c for c in SURVEY_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError("Missing survey columns: " + ", ".join(missing))
    out = df[SURVEY_COLUMNS].copy()
    for col in SURVEY_COLUMNS:
        out[col] = pd.to_numeric(out[col], errors="coerce")
    if out.isna().any().any():
        raise ValueError("Survey data contains blank or non-numeric values.")
    if not np.isfinite(out.to_numpy()).all():
        raise ValueError("Survey data must contain finite values.")
    out = out.sort_values("Distance (m)").reset_index(drop=True)
    if len(out) < 2:
        raise ValueError("At least two survey stations are required.")
    if out["Distance (m)"].duplicated().any():
        raise ValueError("Distance values must be unique.")
    if (out["Depth (m)"] < 0).any() or (out["Velocity (m/s)"] < 0).any():
        raise ValueError("Depth and velocity must be non-negative.")
    if (out["Depth (m)"].iloc[[0, -1]] > 1e-9).any():
        raise ValueError("For a full bank-to-bank cross-section, first and last depths should be zero (water-edge points).")
    return out


def validate_hydrograph(df):
    missing = [c for c in HYDRO_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError("Missing hydrograph columns: " + ", ".join(missing))
    out = df[HYDRO_COLUMNS].copy()
    for col in HYDRO_COLUMNS:
        out[col] = pd.to_numeric(out[col], errors="coerce")
    if out.isna().any().any() or not np.isfinite(out.to_numpy()).all():
        raise ValueError("Hydrograph data must be finite numeric values.")
    out = out.sort_values("Time (hours)").reset_index(drop=True)
    if len(out) < 2 or out["Time (hours)"].duplicated().any():
        raise ValueError("Provide at least two unique time readings.")
    if (out["Discharge (m3/s)"] < 0).any():
        raise ValueError("Discharge cannot be negative.")
    return out
