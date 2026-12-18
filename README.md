[![DOI](https://zenodo.org/badge/github/1496551824.svg)](https://doi.org/10.5281/zenodo.25202485)

# SEAPODYM-THAL — model configuration and simulation output of the global thaliacean model (BioEcoOcean D3.3)

This archive contains the gelatinous zooplankton biomass database used to calibrate the model (`database/`),
the configuration of SEAPODYM-THAL (`model/`), the gelatinous zooplankton (thaliacean) model presented in
Section 4.2 and Annex B of BioEcoOcean Deliverable D3.3, *Zooplankton EOV modelling*, and its simulation output
(`simulations/`). The model runs in **SeapoPym**, the JAX implementation of SEAPODYM-LMTL
(https://github.com/SeapoPym/seapopym), which is archived separately.

SEAPODYM-THAL is the SEAPODYM-LMTL zooplankton model (Lehodey et al., 2010, 2015, 2026) with two functional
groups (an epipelagic resident group and a migrant group) and one change: the transfer efficiency from net
primary production to the age-0 cohort increases exponentially with temperature,

    production[age 0] = E · exp(γE · (Tn − Tn_ref)) · NPP,

where Tn is the Gillooly-normalised temperature seen by each group, as for mortality (Annex B of D3.3).

## Contents

| File | Content |
|---|---|
| `model/blueprint/seapodym_thal.yaml` | SeapoPym blueprint of the model: state variables, parameters, forcings and process graph |
| `model/seapodym_thal_functions.py` | the two process functions of the blueprint that are not part of SeapoPym (`efft:temperature_factor`, `foodlim:limited_npp`) |
| `model/parameters.csv` | parameter values of the model used in D3.3 (calibrated and fixed), with their origin |
| `model/calibration_settings.yaml` | forcings, observations, cost function, optimiser, bounds and cross-validation used to calibrate the model |
| `model/example_run.py` | minimal, self-contained run of the model with the D3.3 parameters on one idealised cell (synthetic forcings) |
| `simulations/SEAPODYM-THAL_thaliacean_biomass_monthly_climatology_1deg.nc` | global monthly climatology of thaliacean carbon biomass simulated with the D3.3 parameters (1°, 12 months, mg C m⁻²; epipelagic resident group, migrant group and total), described in `simulations/README.md` |
| `database/` | global gelatinous zooplankton carbon biomass database (A. Laforge, Mercator Ocean International; Section 4.1 of D3.3), described in `database/README.md`: per tow in mg C m⁻³ (`l0_`), per tow integrated over the sampled layer in mg C m⁻² (`l1_`, 4 or 7 groups), gridded monthly climatologies at 1° and 5° (`l2_`). Each file gives two carbon estimates side by side, columns ending in `_constant_carbon` (constant carbon content per individual of each group, `Generic_carbon_per_ind_v2.xlsx`) and `_size_range` (size-to-mass relationships, `Generic_size_to_mass_v21.xlsx`) |

## Requirements

- Python ≥ 3.12
- SeapoPym, version used in D3.3: commit `f970c7e` of its development repository
  (https://github.com/Ash12H/SeapoPym-JAX), which will be released as SeapoPym v0.2 on
  https://github.com/SeapoPym/seapopym; with its dependencies (JAX, xarray, pandas)

```bash
git clone https://github.com/Ash12H/SeapoPym-JAX.git
git -C SeapoPym-JAX checkout f970c7e
pip install -e SeapoPym-JAX
cd model
python example_run.py
```

`model/example_run.py` prints the mean biomass of the two groups over the last simulated year (about 0.01 g C m⁻²
each with the synthetic forcings).

Reading the simulation output only requires a NetCDF reader, for example with Python:

```python
import xarray as xr
ds = xr.open_dataset("simulations/SEAPODYM-THAL_thaliacean_biomass_monthly_climatology_1deg.nc")
ds.thal_biomass_total  # (time: 12, lat: 170, lon: 360), mg C m-2
```

## Reproducing the D3.3 calibration

The calibration of D3.3 uses the same blueprint and functions with:

- **forcings**: daily climatologies of temperature of the SEAPODYM epipelagic and upper mesopelagic layers, and
  of Silsbe-CAFE satellite NPP, at 1° resolution, on the domain common to all NPP products;
- **observations**: thaliacean carbon biomass per net tow, `database/l1_per_tow_4groups_carbon_m2.csv`
  (`taxon_group` = `Thaliaceans`, column `mgC_m2_mean_constant_carbon`), split into the two model groups by
  sampled layer (`sampled_layer`) and averaged in 5° cells and months (cells with at least 2 tows);
- the settings of `model/calibration_settings.yaml`.

The calibration of D3.3 was run on a preliminary version of the constant-carbon estimate. The archived
version applies the same method to a slightly larger set of tows (about 0.2 % more thaliacean tows). For the
tows present in both, the thaliacean values agree within the Monte Carlo noise (median ratio 1.00; 90 % of
tows within ±4 %).

## Simulation output

`simulations/` holds the climatological seasonal cycle of thaliacean biomass simulated by SEAPODYM-THAL with
the parameters of `model/parameters.csv`. The model is forced by a day-of-year climatology (1998–2024) of
temperature and layer depths (Copernicus Marine, SEAPODYM-LMTL forcing) and of Silsbe-CAFE NPP (Ryan-Keogh et
al. compilation, v1.4), run to a periodic state (3-year spin-up, 6 time steps per day), and the monthly means
of the last simulated year are kept. Land and cells outside the model domain are missing. The file follows the
CF-1.8 conventions, and its global attributes give the parameters, forcings and calibration target.

## Citation

Please cite BioEcoOcean Deliverable D3.3 and SeapoPym (Lehodey et al., 2026) when using this configuration or
the simulation output, and the database and its original sources as described in `database/README.md` when
using the observations.

## Licence

One licence per folder:

- `model/` (code and configuration: functions, blueprint, parameter table, calibration settings, example
  script): GNU General Public License v3.0 or later (GPLv3), see `model/LICENSE`, the licence of SeapoPym
  itself from v0.2.
- `simulations/` (model output): Creative Commons Attribution 4.0 International (CC BY 4.0), see
  `simulations/LICENSE`.
- `database/`: Creative Commons Attribution 4.0 International (CC BY 4.0), with the source conditions given in
  `database/README.md`.

## Funding

BioEcoOcean has received funding from the European Union's Horizon Europe research and innovation programme
under grant agreement No 101136748.
