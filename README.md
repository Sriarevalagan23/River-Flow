# RiverFlow – River Discharge and Flood Volume Estimation

An educational Python/Streamlit engineering application for numerical integration of river cross-sections and flood hydrographs.

## Features
- Manual survey editing and CSV/Excel import
- Cross-sectional profile and trapezoidal panel areas
- Composite Trapezoidal, Simpson 1/3 and Simpson 3/8 rules
- Discharge estimation by integrating depth × depth-averaged velocity
- Flood volume from a discharge-time hydrograph
- Simplified water-level sensitivity scenario
- PDF and CSV report exports

## Requirements
Python 3.10+ recommended.

## Install and run (macOS/Linux)
```bash
cd RiverFlow
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Open the local URL printed by Streamlit, normally http://localhost:8501.

## Survey file format
Required columns (exact names):
- `Distance (m)`
- `Depth (m)`
- `Velocity (m/s)`

Include both water-edge stations with zero depth. Distances must be unique and increasing after sorting. Depth and velocity must be non-negative.

## Hydrograph file format
Required columns:
- `Time (hours)`
- `Discharge (m3/s)`

At least two unique times are required. Discharge must be non-negative. Irregular time intervals are supported by the trapezoidal integration.

## Mathematics
Cross-sectional area:
A = integral d(x) dx

Discharge:
Q = integral d(x) v(x) dx

Flood volume:
V = integral Q(t) dt

Composite Trapezoidal Rule supports unequal spacing. Composite Simpson 1/3 requires equal spacing and an even number of intervals. Composite Simpson 3/8 requires equal spacing and an interval count divisible by three.

## Important assumptions and limitations
- Velocity values should represent depth-averaged velocity at each vertical/station.
- This tool estimates cross-sectional flow and integrated volume; it is not a certified flood forecasting or warning system.
- The scenario page is a simplified sensitivity analysis. It is not a hydraulic model and does not simulate floodplain inundation.
- Numerical differences between methods are not automatically true errors. Error requires a known independent reference or exact solution.
- Real river surveys should follow applicable hydrometric standards and be reviewed by qualified professionals.

## Suggested capstone demonstration
1. Open Dashboard and explain the KPIs.
2. Edit or upload the cross-section survey.
3. Show the river profile and panel area calculations.
4. Compare the three numerical methods and explain applicability conditions.
5. Estimate discharge using depth × velocity.
6. Upload/edit the hydrograph and estimate flood volume.
7. Change simulation parameters and explain assumptions.
8. Generate the PDF report.
