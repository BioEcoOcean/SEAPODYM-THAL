"""Minimal run of SEAPODYM-THAL with the calibrated parameters of D3.3, on one idealised ocean cell.

The forcings are synthetic (seasonal cycles of temperature and NPP at 45°N) so that the example runs without
any data. To reproduce D3.3, replace them by the daily climatology of temperature (epipelagic and upper
mesopelagic layers) and of Silsbe-CAFE NPP at the observed cells, as described in README.md.

Run: python example_run.py   (with SeapoPym installed, see README.md)
"""

from pathlib import Path

import numpy as np
import pandas as pd
import xarray as xr

import seapopym.functions.lmtl  # noqa: F401  (registers the lmtl:* functions)
from seapopym.blueprint import Blueprint, Config, ExecutionParams
from seapopym.compiler import compile_model
from seapopym.engine import simulate

import seapodym_thal_functions  # noqa: F401  (registers efft:temperature_factor and foodlim:limited_npp)

HERE = Path(__file__).resolve().parent
DAY = 86400.0
YEARS = 4  # 3 years of spin-up + 1 analysed year, as in the calibration

# --- Parameters (parameters.csv); two groups: 0 = epipelagic resident, 1 = migrant -----------------------
params = {
    "efficiency": [2.159746654797e-04, 3.758225939236e-04],
    "gamma_e": [0.3018039464950561] * 2,
    "lambda_0": [0.0692199 / DAY] * 2,  # 1/day -> 1/s
    "gamma_lambda": [0.134] * 2,
    "tau_r_0": [0.0] * 2,
    "gamma_tau_r": [0.0] * 2,
}
cohort_ages = np.array([0.0, DAY])  # tau_r_0 = 0: two daily cohorts, recruitment within the first day
parameters = {k: xr.DataArray(np.asarray(v, np.float64), dims=["F"]) for k, v in params.items()}
parameters.update({
    "t_ref": xr.DataArray(0.0),
    "cohort_ages": xr.DataArray(cohort_ages, dims=["C"]),
    "day_layer": xr.DataArray([0, 1], dims=["F"]),
    "night_layer": xr.DataArray([0, 0], dims=["F"]),
})

# --- Synthetic forcings: one cell at 45°N, daily, repeated climatological year ----------------------------
n_days = 365 * YEARS
dates = pd.date_range("1999-01-01", periods=n_days + 1, freq="D")
doy = (np.arange(n_days + 1) % 365) + 1
season = np.cos(2 * np.pi * (doy - 225) / 365)  # maximum in mid-August
t_epi = 12.0 + 5.0 * season
t_meso = 7.0 + 1.0 * season
npp = 400.0 + 300.0 * np.cos(2 * np.pi * (doy - 160) / 365)  # mg C m-2 d-1
coords = {"T": dates, "Y": [0], "X": [0]}
forcings = {
    "latitude": xr.DataArray([45.0], dims=["Y"], coords={"Y": [0]}),
    "temperature": xr.DataArray(
        np.stack([t_epi, t_meso, t_meso], axis=1)[:, :, None, None].astype(np.float32),
        dims=["T", "Z", "Y", "X"], coords={**coords, "Z": [0, 1, 2]},
    ),
    "primary_production": xr.DataArray(  # mg C m-2 d-1 -> g C m-2 s-1
        (npp / (DAY * 1000))[:, None, None].astype(np.float32), dims=["T", "Y", "X"], coords=coords,
    ),
    "day_of_year": xr.DataArray(doy.astype(np.float64), dims=["T"], coords={"T": dates}),
}

initial_state = {
    "biomass": xr.DataArray(np.zeros((2, 1, 1)), dims=["F", "Y", "X"]),
    "production": xr.DataArray(np.zeros((2, len(cohort_ages), 1, 1)), dims=["F", "C", "Y", "X"]),
}

config = Config(
    parameters=parameters,
    forcings=forcings,
    initial_state=initial_state,
    execution=ExecutionParams(time_start=str(dates[0].date()), time_end=str(dates[-1].date()), dt="4h",
                              forcing_interpolation="linear"),
)
model = compile_model(Blueprint.load(HERE / "blueprint" / "seapodym_thal.yaml"), config)
state, outputs = simulate(model, export_variables=["biomass"])

biomass = np.asarray(outputs["biomass"])[:, :, 0, 0]  # (time, group), g C m-2
last_year = biomass[-365 * 6:]  # 6 steps per day
print("Mean biomass over the last year (g C m-2): resident = %.3g, migrant = %.3g"
      % tuple(last_year.mean(axis=0)))
