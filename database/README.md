# Global gelatinous zooplankton carbon biomass database (BIOECOOCEAN D3.3)

This database gives carbon biomass estimates of gelatinous zooplankton from net observations:
thaliaceans (salps, doliolids, pyrosomes), appendicularians, cnidarians (hydrozoans, siphonophores
included, and scyphozoans) and ctenophores. It is the database described in Section 4.1 of
BIOECOOCEAN Deliverable D3.3 (*Zooplankton EOV modelling*) and used to calibrate the SEAPODYM-THAL
model.

Author: Antoine Laforge, Mercator Ocean International.

## Contents

| File | One row per | Rows |
|---|---|---|
| `l0_per_tow_carbon_m3.csv` | tow × observed group | 99,762 (39,919 tows) |
| `l1_per_tow_4groups_carbon_m2.csv` | tow × group (4 groups) | 78,029 |
| `l1_per_tow_7groups_carbon_m2.csv` | tow × group (7 groups) | 86,540 |
| `l2_gridded_1deg_clim_monthly.csv` | 1° cell × calendar month × group (4 groups) | 19,344 (5,190 cells) |
| `l2_gridded_5deg_clim_monthly.csv` | 5° cell × calendar month × group (4 groups) | 6,857 |
| `l2_gridded_7groups_1deg_clim_monthly.csv` | 1° cell × calendar month × group (7 groups) | 23,477 |
| `l2_gridded_7groups_5deg_clim_monthly.csv` | 5° cell × calendar month × group (7 groups) | 8,378 |
| `Generic_size_to_mass_v21.xlsx` | Size-to-mass equations, generic curves, species size ranges per biome, conversion factors and migrant categories used by the size-range estimate | |
| `Generic_carbon_per_ind_v2.xlsx` | Carbon per individual of each group used by the constant-carbon estimate | |

**Groups.**
- *Observed groups* (L0): Salps, Doliolids, Pyrosomes, Appendicularia, Hydrozoa, Scyphozoa, Ctenophora, plus Thaliacea and Medusozoa for records not identified further.
- *4 groups* (L1, L2): Appendicularians; Thaliaceans = Salps + Doliolids + Pyrosomes + Thaliacea; Cnidarians = Hydrozoa + Scyphozoa + Medusozoa; Ctenophora.
- *7 groups*: the resolved observed groups only. Rows of unresolved Thaliacea and Medusozoa are left out of the 7-group files and counted only in the 4-group files.

## Two carbon estimates, both from abundance

Most programmes report abundance (ind m⁻³), not biomass. Both estimates convert abundance to carbon,
and they are given side by side for exactly the same tows and cells. Column names end in
`_size_range` or `_constant_carbon`. Biomass measured by the sources is not used by either estimate.

1. **Size range** (`*_size_range`)
   - **Size range of each record.** It comes from the gelatinous zooplankton biome (A–D, column `gz_biome`) of the tow:
     - If the taxon is listed for that biome, its own size-to-mass equation and literature size range are used (`pathway_size_range` B).
     - Otherwise, the generic curve log₁₀ C = a + b log₁₀ L of the group and biome is used, with its 5th–95th percentile sizes (`pathway_size_range` C; curve in `generic_curve_size_range`).
     - Sizes reported by the source narrow the range or fix the size (`size_cases_size_range`, `n_rows_length_size_range`).
   - **Carbon per individual.** The range is taken as log-uniform and split at its geometric midpoint into two equally abundant halves. In each of 5,000 Monte Carlo iterations, the proportion of small individuals is drawn as p ~ U(0, 1). The carbon per individual is then p·C_small + (1 − p)·C_large.
   - **Uncertainty.** It reflects the unknown size structure of the catch and, where several species or curves are possible, the unknown identity.
2. **Constant carbon** (`*_constant_carbon`)
   - **Carbon per individual.** One carbon content per individual and group, whatever the biome and size (Luo et al., 2020; Lucas et al., 2014), in mg C ind⁻¹: Salps 1.5, Doliolids 0.0192, Pyrosomes 22.9, Appendicularia 0.0067, Hydrozoa 0.917, Scyphozoa 454.7, Ctenophora 10.3.
   - **Conversion.** Carbon = abundance × carbon per individual (`pathway_constant_carbon` CPI; workbook group in `cpi_group_constant_carbon`).
   - **Uncertainty.** In each iteration and tow, the carbon per individual is drawn from a log-normal distribution with the spread between the species of the group (SD of log₁₀). The workbook value is the mean of the draws.
   - **Purpose.** This estimate allows comparison with earlier gelatinous biomass compilations. It does not represent the size variability between regions and species.

Both estimates use 5,000 Monte Carlo iterations (seed 42). Unidentified thaliaceans are converted
as 50 % salps and 50 % doliolids, and unidentified medusozoans as hydrozoans. Observed groups are
summed into the 4 groups iteration by iteration. The mean and the 2.5th / 97.5th percentiles are
taken over the iterations.

For the 4 groups, the two estimates have the same order of magnitude but can differ markedly for a
group. Median L1 biomass per tow (mg C m⁻², size range vs constant carbon):

| Group | Size range | Constant carbon |
|---|---|---|
| Appendicularians | 0.84 | 1.49 |
| Thaliaceans | 1.09 | 3.88 |
| Cnidarians | 108 | 69 |

## Levels

- **L0**: carbon concentration over the sampled depth range (mg C m⁻³) per tow and observed group.
  - All net tows are included, day, night and unknown.
  - A tow is one net deployment: source, project, station, date and time, position, depths, gear, sampling mode and filtered volume.
- **L1**: depth-integrated carbon biomass (mg C m⁻²) per tow and group.
  - **Layers.** L1 is the epipelagic layer [0, `z_epi_clim`] and L2 the upper mesopelagic layer [`z_epi_clim`, `z_uppermeso_clim`], from a daily climatology.
  - **Layer assignment.** A tow covering at least 50 % of L1+L2 is assigned `sampled_layer` L1+L2. Otherwise it is assigned the layer it covers most. The tow is integrated over its sampled depth (`integration_depth`; horizontal tows over the thickness of their layer).
  - **Migrant category.** It comes from the literature: salps, pyrosomes, scyphozoans and ctenophores are migrants; doliolids, appendicularians and hydrozoans are not. A 4-group value is non-migrant only if all its observed groups are.
  - **`grid_status`.** It says whether the tow enters L2 (`kept`) or why not.
- **L2**: monthly climatologies (all years pooled, one value per calendar month) on 1° and 5° grids.
  - **Tows used.** Only tows that sample the whole population of a group: `grid_status` = `kept`, i.e. non-horizontal tows covering at least 50 % of L1 or L1+L2. For migrants, day or night must also be known, and the tow must not be limited to L1 by day.
  - **Value.** `mgC_m2_mean_<estimate>` is the mean of the tows in the cell.
  - **Three 95 % intervals:**
    - conversion: `mc_mgC_m2_p2_5` / `mc_mgC_m2_p97_5`, Monte Carlo;
    - sampling: `boot_mgC_m2_p2_5` / `boot_mgC_m2_p97_5`, bootstrap of the tows, 1,000 replicates;
    - total: `mgC_m2_p2_5` / `mgC_m2_p97_5`, both combined.
  - The sampling and total intervals are given only for cells with at least 3 tows.
  - `lat_pix` / `lon_pix` are cell centres.

## Columns

**Identification and sampling**

| Column | Meaning |
|---|---|
| `tow_id` | tow identifier, links the L0 and L1 files |
| `source` | dataset: COPEPOD (NOAA COPEPOD), JeDI, KRILLBASE, IMOS, PAPA (Line P programme), BATS, LTER Palmer Station, CalCOFI, PANGAEA - Luskow2023 (Lüskow et al., 2023) |
| `station` | named fixed station, `nd` otherwise |
| `date`, `year`, `month`, `day` | sampling date |
| `lon`, `lat` | position (degrees East, −180 to 180; degrees North) |
| `solartime` | day or night, from the solar elevation at the time and place of the tow |
| `mindepth`, `maxdepth` | depth range of the tow (m) |
| `gear`, `net_opening`, `mesh_size`, `sampling_mode` | net, mouth area or diameter (source units), mesh (mm), tow type (vertical, oblique, horizontal) |

**Taxon and abundance**

| Column | Meaning |
|---|---|
| `taxon_group`, `taxon_group_worms`, `taxon_group_aphia_id` | group; accepted WoRMS name and AphiaID |
| `group`, `group_worms`, `group_aphia_id` | 4-group the row is summed into (L0, 7-group L1) |
| `summed_groups`, `summed_taxa` | observed groups and taxa summed in the row (L1) |
| `abundance`, `units_abundance` | summed abundance of the row (ind m⁻³) |
| `n_rows` | number of observation records summed (L0) |

**Environment**

| Column | Meaning |
|---|---|
| `longhurst_code` | Longhurst province |
| `gz_biome` | gelatinous zooplankton biome: A warm oligotrophic stratified, B productive pulsed, C Southern Ocean cold, D boreal–Arctic cold seasonal |
| `z_epi_clim`, `z_uppermeso_clim` | bases of the epipelagic and upper mesopelagic layers (m), daily climatology |
| `seafloor_depth`, `dist_to_coast_km` | bathymetry (m) and distance to the coast (km) |
| `temperature_epi_clim`, `<npp product>_clim` | epipelagic temperature (°C) and net primary production of 6 products (behrenfeld_cbpm, behrenfeld_vgpm, eppley_vgpm, npp_seapodym, silsbe_cafe, westberry_cbpm), climatology 1998–2024 at the day of year of the tow |
| `<npp product>`, `temperature_z0`, `temperature_z1` | the same products and the temperatures of the epipelagic and upper mesopelagic layers at the date of the tow (`nd` before 1998 / after 2024) |

**Layers and gridding (L1)**

| Column | Meaning |
|---|---|
| `sampled_layer`, `layer_status`, `layer_fraction`, `total_overlap`, `fraction_to_boundary` | layer assignment (L1) |
| `integration_depth` | depth (m) by which the concentration is multiplied to obtain mg C m⁻² (L1) |
| `migrant_category`, `grid_status` | migrant or non-migrant; use in L2 (L1) |

**Cells (L2)**

| Column | Meaning |
|---|---|
| `n_tows`, `n_positive`, `n_day`, `n_night`, `n_L1`, `n_L1_L2`, `n_migrant`, `sources`, `n_years`, `year_min`, `year_max`, `n_dates`, … | the tows of the cell (identical for both estimates) |

**Carbon estimates**

| Column | Meaning |
|---|---|
| `mgC_m3_mean_<estimate>`, `mgC_m3_p2_5_<estimate>`, `mgC_m3_p97_5_<estimate>` | L0 carbon concentration (mg C m⁻³): Monte Carlo mean and 95 % interval |
| `mgC_m2_mean_<estimate>`, `mgC_m2_p2_5_<estimate>`, `mgC_m2_p97_5_<estimate>` | L1 depth-integrated carbon (mg C m⁻²): Monte Carlo mean and 95 % interval; L2: cell mean and total 95 % interval |
| `mc_…`, `boot_…`, `mgC_m2_median / std / sem / cv / min / max / gmean_pos_<estimate>` | L2 conversion and sampling intervals and statistics of the tows in the cell |

`<estimate>` is `size_range` or `constant_carbon`.

**Missing values** are written as `nd`. Read the files as text first, or for example
`pd.read_csv(f, na_values="nd", dtype={"station": str})` in Python.

## Notes for use

- Gears differ widely in mesh size and mouth area, and no correction for net selectivity is
  applied.
- Tows without usable depths, or horizontal tows without layer depth, have no depth-integrated
  value (`nd`) in L1.

## Provenance

- **Size-range estimate:** `scripts/biomass/4R_biomass_products_MC4.ipynb` (product MC4).
- **Constant-carbon estimate:** `scripts/biomass/5_constant_carbon_from_abundance.py`. It applies the method of `4O_biomass_products_MC3.ipynb` to the abundances and tows of MC4.
- **Assembly:** `scripts/biomass/5_build_database_D3_3.py` of the seapopym-gelatinous project.

Observation sources: NOAA COPEPOD (O'Brien, 2014), JeDI (Lucas et al., 2014), IMOS (Eriksen et
al., 2019), BATS (Stone and Steinberg, 2014), KRILLBASE (Atkinson et al., 2017), Line P (Galbraith,
2021), Palmer LTER (Steinberg et al., 2015), CalCOFI (Ohman and Smith, 1995), Lüskow et al. (2023).
Please cite the original datasets together with this database.
