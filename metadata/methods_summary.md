# Methods summary

This document summarizes the calculations represented in the catchment-scale cryosphere–lake attribution dataset.

## 1. Lake water storage change

Lake water storage change was derived by combining lake area information and satellite-altimetry-based water-level change. Catchment-scale lake storage change was aggregated from lake-level records.

For each lake or catchment, storage change is expressed as water volume change per year.

Common units in this repository:

- `mcm yr^-1`: million cubic metres per year.
- `Gt yr^-1`: gigatonnes per year, treated as approximately equivalent to 1000 million cubic metres of water per year.

## 2. Potential ground-ice meltwater equivalent

Potential ground-ice meltwater equivalent was derived from InSAR-constrained long-term subsidence associated with permafrost degradation. The conversion from ground-ice volume loss to liquid-water equivalent uses the density ratio between ice and water.

This value should be interpreted as a potential water-equivalent release associated with ground-ice loss, not direct lake inflow.

## 3. Glacier meltwater equivalent

Glacier meltwater equivalent was estimated from glacier mass-balance information aggregated to the lake-catchment scale and converted to water equivalent.

Negative glacier meltwater-equivalent values indicate glacier mass gain during the analysis period and are flagged accordingly.

## 4. Contribution ratios

Contribution ratios were calculated as:

```text
ground_ice_contribution_pct = ground_ice_meltwater_gt_yr / lake_storage_change_gt_yr * 100

glacier_contribution_pct = glacier_meltwater_gt_yr / lake_storage_change_gt_yr * 100
```

These ratios are intended to compare relative magnitudes and potential explanatory capacity. They are not direct hydrological inflow fractions.

## 5. Reliability flags

Contribution ratios can become extremely large when the lake storage change denominator is close to zero or negative. Such cases are retained for completeness but should be interpreted cautiously using the reliability flags described in `data_quality_flags.md`.
