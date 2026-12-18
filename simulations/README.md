# SEAPODYM-THAL simulation output: global monthly climatology of thaliacean biomass (BioEcoOcean D3.3)

This folder holds the simulation output of SEAPODYM-THAL, the global model of gelatinous zooplankton
(thaliaceans: salps, doliolids and pyrosomes) developed in BioEcoOcean and presented in Section 4.2 and Annex B of
Deliverable D3.3, *Zooplankton EOV modelling*. It is the run used for the results of D3.3. The model configuration that produced it is in `../model/`, and the observations used to
calibrate it are in `../database/`.

| File | Content |
|---|---|
| `SEAPODYM-THAL_thaliacean_biomass_monthly_climatology_1deg.nc` | the simulation output (NetCDF-4, 4.7 MB) |
| `LICENSE` | Creative Commons Attribution 4.0 International (CC BY 4.0) |

## What the file contains

The **climatological seasonal cycle** of thaliacean carbon biomass, integrated over the water column, at 1°
resolution over the global ocean. It is a mean year, not a time series: each of the 12 time steps is a calendar
month of the periodic state of the model forced by a mean (1998–2024) year.

| | |
|---|---|
| Format | NetCDF-4 (compressed), CF-1.8 conventions |
| Grid | regular 1° × 1° grid, cell centres from 84.5° S to 84.5° N and 179.5° W to 179.5° E (`lat` 170 × `lon` 360) |
| Time | 12 climatological months (`time` = middle of each month of a nominal year 1998; `climatology_bounds` = 1998–2024, CF climatological time) |
| Ocean cells with data | 35 105 cells (75.5° S – 81.5° N) |
| Missing values | `NaN`: land, and ocean cells outside the model domain (see below) |
| Units | mg C m⁻² (carbon biomass per square metre of sea surface, integrated over the layers inhabited by each group) |

Variables, all `float32` with dimensions `(time, lat, lon)`:

| Variable | Content |
|---|---|
| `thal_biomass_epi_resident` | biomass of the **epipelagic resident group** (G0): thaliaceans staying in the epipelagic layer day and night |
| `thal_biomass_migrant` | biomass of the **migrant group** (G1): thaliaceans performing diel vertical migration, in the upper mesopelagic layer by day and in the epipelagic layer at night |
| `thal_biomass_total` | total thaliacean biomass, G0 + G1 |
| `climatology_bounds` | the years over which the forcing climatology was computed, for each month |

The global attributes of the file give the model structure, the parameter values, the forcings, the calibration
target and the references.

### Orders of magnitude

Annual mean of the total biomass: median 38 mg C m⁻² over the ocean cells, 90 % of the cells between 2 and
190 mg C m⁻², maximum about 480 mg C m⁻². Both groups contribute about half of the biomass. The **global stock is
24 Tg C** (24 million tonnes of carbon), of the same order as the observation-based estimate for all gelatinous
zooplankton (38 Tg C; Lucas et al., 2014). Biomass is highest in the tropics, especially in the equatorial Pacific,
the Indian Ocean and the Caribbean, and about 50 times lower in the Southern Ocean (Section 4.2 of D3.3).

## How it was produced

**Model.** SEAPODYM-THAL is the SEAPODYM-LMTL zooplankton model (Lehodey et al., 2010, 2015, 2026), run in
SeapoPym (https://github.com/SeapoPym/seapopym) without horizontal
transport, with two functional groups (resident, migrant)

Biomass is produced from NPP, ages through
daily cohorts, and is lost by a mortality that increases with temperature. Each group sees
the temperature of the layers it inhabits, weighted by day length.

**Parameters** (`../model/parameters.csv`):

| Parameter | Value | Status |
|---|---|---|
| E, resident group | 2.16 × 10⁻⁴ | calibrated |
| E, migrant group | 3.76 × 10⁻⁴ | calibrated |
| γE | 0.302 °C⁻¹ | calibrated |
| λ₀ | 0.0692 d⁻¹ | fixed from the literature (thaliacean lifespan) |
| γλ | 0.134 °C⁻¹ | fixed from the literature |

**Forcings.** Day-of-year climatology (1998–2024) at 1°, repeated each year:

- temperature and depths of the SEAPODYM epipelagic and upper mesopelagic layers (Copernicus Marine, forcing of
  SEAPODYM-LMTL);
- satellite net primary production, Silsbe et al. (2016) CAFE algorithm, from the multi-product compilation of
  Ryan-Keogh et al. (v1.4).

**Domain.** Ocean cells where all the NPP products tested in D3.3 are defined; other cells are missing.

**Run.** Time step of 4 hours (6 steps per day), 3-year spin-up to a periodic state; the file holds the monthly means
of the last simulated year.

**Calibration.** The three free parameters were fitted against the thaliacean carbon biomass of the BioEcoOcean
global gelatinous zooplankton database (`../database/`, constant carbon content per individual), per net tow,
split into the two groups by sampled layer and averaged in 5° cells and months (1763 observations in 508 cells).
The cost function is the NRMSE of the logarithm of biomass. Details: `../model/calibration_settings.yaml`.

**Evaluation.** In spatial cross-validation (four ocean regions, each left out in turn), the out-of-sample NRMSE is
0.94 (1 = no better than the mean of the observations) and the correlation between the modelled and observed
spatial patterns is r = +0.56 (Section 4.2 of D3.3).

## Limitations

- The output depends on the conversion of observed abundances to carbon. With the size-based estimate of the
  database (`_size_range` columns) instead of the constant-carbon one, the model retrieves a much weaker signal;
  the size-based estimate is about 4 times higher than the constant-carbon one in cold waters (below 5 °C) and
  7 to 25 times lower in warm waters (above 15 °C). The 24 Tg C should be read as one
  estimate within a wide range (Section 4.2 of D3.3).
- It is a climatology: it gives the mean seasonal cycle, not interannual variability or trends.
- The model has no horizontal transport, and the three groups of thaliaceans (salps, doliolids, pyrosomes) are
  not separated.

## Reading the file

```python
import xarray as xr

ds = xr.open_dataset("SEAPODYM-THAL_thaliacean_biomass_monthly_climatology_1deg.nc")
annual_mean = ds.thal_biomass_total.mean("time")            # mg C m-2
july = ds.thal_biomass_total.sel(time=ds.time.dt.month == 7)
```

## Citation

Please cite BioEcoOcean Deliverable D3.3, *Zooplankton EOV modelling* (Albernhe et al., 2026), and SeapoPym
(Lehodey et al., 2026) when using this output.

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0), see `LICENSE`.

## Contact

Sarah Albernhe, Mercator Ocean International — salbernhe@mercator-ocean.fr

## Funding

BioEcoOcean has received funding from the European Union's Horizon Europe research and innovation programme under
grant agreement No 101136748.
