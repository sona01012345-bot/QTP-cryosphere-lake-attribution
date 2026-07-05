# Data-quality and reliability flags

The following flags are used to guide interpretation of catchment-scale attribution ratios.

| flag | category | definition | recommended interpretation |
| --- | --- | --- | --- |
| robust | contribution_reliability_flag | Lake storage change is positive and ratios are within a stable range. | Suitable for quantitative comparison. |
| high_ratio | contribution_reliability_flag | At least one cryospheric contribution ratio exceeds 100% but does not exceed 500%. | Interpret as relative magnitude indicator; check catchment context. |
| extreme_ratio | contribution_reliability_flag | At least one cryospheric contribution ratio exceeds 500%. | Likely caused by small lake-storage denominator or local mismatch; do not interpret as direct hydrological fraction. |
| small_lake_storage_denominator | contribution_reliability_flag | Lake storage increase is positive but smaller than 1 mcm yr-1. | Ratios are sensitive to small denominator. |
| lake_storage_decrease | contribution_reliability_flag | Lake storage change is zero or negative during the study period. | Contribution fraction is not suitable for gain attribution. |
| glacier_value_unavailable_or_absent | cryosphere_data_flag | No glacier meltwater value was available for the catchment in this table. | May indicate no glacier within the catchment or missing glacier-data match; verify with spatial data before secondary analysis. |
| glacier_mass_gain | cryosphere_data_flag | Glacier meltwater equivalent is negative, indicating glacier mass gain rather than meltwater supply. | Do not interpret as glacier-melt contribution. |
| ground_ice_mass_gain_or_uplift | cryosphere_data_flag | Potential ground-ice meltwater is negative, indicating uplift or non-thaw signal in the aggregation. | Treat as non-meltwater signal for attribution. |
| ground_ice_value_available | cryosphere_data_flag | Ground-ice meltwater-equivalent value is available. | Use with contribution_reliability_flag. |
| glacier_value_available | cryosphere_data_flag | Glacier meltwater-equivalent value is available. | Use with contribution_reliability_flag. |

## General interpretation

- `OK` indicates that the ratio is directly interpretable as a relative magnitude indicator under the dataset assumptions.
- `small_lake_storage_denominator` and `extreme_ratio` indicate that the contribution ratio is mathematically unstable because lake storage change is very small.
- `lake_storage_decrease` indicates that the lake storage change denominator is negative.
- `glacier_mass_gain` indicates that glacier mass balance implies net glacier mass gain rather than meltwater contribution.
- `no_glacier_present` or `glacier_data_unavailable` should not be interpreted as zero contribution unless explicitly stated in the source table.

These flags do not necessarily mean that the underlying observations are invalid. They indicate how the contribution ratios should be interpreted.
