# Variable dictionary

| variable | sheet | unit/type | description |
| --- | --- | --- | --- |
| catchment_type | S1_Catchment_Stats | text | Original grouping type of the catchment-lake association. |
| catchment_id | S1_Catchment_Stats | integer | Unique catchment identifier. |
| catchment_name_cn | S1_Catchment_Stats | text | Chinese catchment name. |
| catchment_name_en | S1_Catchment_Stats | text | English catchment name. |
| lake_count | S1_Catchment_Stats | integer | Number of lake rows grouped into the catchment. |
| lake_ids | S1_Catchment_Stats | text | Lake identifiers included in the catchment. |
| lake_names_cn | S1_Catchment_Stats | text | Chinese lake names included in the catchment. |
| lake_names_en | S1_Catchment_Stats | text | English lake names included in the catchment. |
| lake_storage_change_mcm_yr | S1_Catchment_Stats | mcm yr-1 | Annual lake water-storage change aggregated over 2017-2022. |
| lake_area_km2 | S1_Catchment_Stats | text | Lake area used for catchment aggregation. |
| ground_ice_signed_mcm_yr | S1_Catchment_Stats | mcm yr-1 | Signed ground-ice storage change. Negative values indicate loss. |
| ground_ice_meltwater_mcm_yr | S1_Catchment_Stats | mcm yr-1 | Potential liquid-water equivalent released from ground-ice loss. |
| ground_ice_contribution_pct | S1_Catchment_Stats | % | Potential ground-ice meltwater divided by lake-storage increase. |
| glacier_signed_mcm_yr | S1_Catchment_Stats | mcm yr-1 | Signed glacier mass/storage change. Negative values indicate mass loss. |
| glacier_meltwater_mcm_yr | S1_Catchment_Stats | mcm yr-1 | Water-equivalent glacier mass loss. Negative values indicate mass gain. |
| glacier_contribution_pct | S1_Catchment_Stats | % | Glacier meltwater equivalent divided by lake-storage increase. |
| recharge_type_original | S1_Catchment_Stats | text | Original recharge classification from the working table. |
| recharge_type | S1_Catchment_Stats | text | Standardized recharge classification in snake_case. |
| data_quality_flag_original | S1_Catchment_Stats | text | Original data-quality flag from the working table. |
| cryosphere_data_flag | S1_Catchment_Stats | text | Standardized flag describing availability and sign of cryospheric values. |
| contribution_reliability_flag | S1_Catchment_Stats | text | Flag describing reliability of contribution ratios. |
| lake_storage_change_gt_yr | S1_Catchment_Stats | Gt yr-1 | Annual lake water-storage change in Gt yr-1. |
| ground_ice_meltwater_gt_yr | S1_Catchment_Stats | Gt yr-1 | Potential ground-ice meltwater equivalent in Gt yr-1. |
| glacier_meltwater_gt_yr | S1_Catchment_Stats | Gt yr-1 | Glacier meltwater equivalent in Gt yr-1. |
| lake_id | Raw_Lake_Rows | integer | Original lake-level field standardized from the uploaded source table. |
| lake_name_cn | Raw_Lake_Rows | text | Original lake-level field standardized from the uploaded source table. |
| lake_name_en | Raw_Lake_Rows | text | Original lake-level field standardized from the uploaded source table. |
| catchment_lake_storage_total_mcm_yr | Raw_Lake_Rows | mcm yr-1 | Original lake-level field standardized from the uploaded source table. |
| catchment_lake_area_total_km2 | Raw_Lake_Rows | km2 | Original lake-level field standardized from the uploaded source table. |
| ground_ice_signed_kg_yr | Raw_Lake_Rows | kg yr-1 | Original lake-level field standardized from the uploaded source table. |
| blank1 | Raw_Lake_Rows | text | Original lake-level field standardized from the uploaded source table. |
| ground_ice_rate_signed | Raw_Lake_Rows | text | Original lake-level field standardized from the uploaded source table. |
| blank2 | Raw_Lake_Rows | text | Original lake-level field standardized from the uploaded source table. |
| glacier_signed_kg_yr | Raw_Lake_Rows | kg yr-1 | Original lake-level field standardized from the uploaded source table. |
| glacier_rate_signed | Raw_Lake_Rows | text | Original lake-level field standardized from the uploaded source table. |
