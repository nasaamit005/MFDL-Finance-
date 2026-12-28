# MFDL-Finance

## Project overview

MFDL-Finance is a quantitative finance and financial econometrics project.
Its development combines financial data analysis, statistical modelling,
quantitative methods, model evaluation, computational validation and
organized project outputs.

This documentation describes the repository as it exists at the time of
the Section 10.9 inventory. File catalogues are generated from the project
directory rather than from assumed repository contents.

## Project directory

```text
/content/drive/MyDrive/MFDL-Finance
```

## Repository organization

The repository structure below is generated from the current project
directory. The listing is limited to a maximum depth of four levels.

```text
MFDL-Finance/
├── data/
│   ├── external/
│   ├── interim/
│   ├── metadata/
│   │   ├── mfdl03_calendar_alignment_metadata.json
│   │   ├── mfdl03_consolidated_data_provenance.json
│   │   ├── mfdl03_current_environment_metadata.json
│   │   ├── mfdl03_data_cleaning_metadata.json
│   │   ├── mfdl03_data_quality_validation.json
│   │   ├── mfdl03_data_source_configuration.json
│   │   ├── mfdl03_data_source_governance.txt
│   │   ├── mfdl03_environment_verification.json
│   │   ├── mfdl03_final_completion_assessment.json
│   │   ├── mfdl03_historical_data_collection_metadata.json
│   │   ├── mfdl03_market_universe.csv
│   │   ├── mfdl03_package_environment_audit.csv
│   │   ├── mfdl03_package_versions.json
│   │   ├── mfdl03_return_calculation_metadata.json
│   │   ├── mfdl03_section_310_execution_report.json
│   │   ├── mfdl04_empirical_distribution_metadata.json
│   │   ├── mfdl04_section45_execution_metadata.json
│   │   ├── mfdl04_section46_execution_metadata.json
│   │   ├── mfdl04_section47_execution_metadata.json
│   │   ├── mfdl04_section48_execution_metadata.json
│   │   ├── mfdl04_section49_execution_metadata.json
│   │   ├── mfdl04_section_43_execution_metadata.json
│   │   ├── mfdl04_section_43_plotly_metadata.json
│   │   ├── mfdl04_section_44_execution_metadata.json
│   │   ├── mfdl04_section_44_plotly_metadata.json
│   │   ├── mfdl05_section52_metadata.json
│   │   ├── mfdl05_section53_metadata.json
│   │   ├── mfdl05_section54_metadata.json
│   │   ├── mfdl05_section55_metadata.json
│   │   └── mfdl05_section56_metadata.json
│   ├── processed/
│   │   ├── cleaned_returns/
│   │   │   ├── 000001_SS_cleaned_returns.csv
│   │   │   ├── AXJO_cleaned_returns.csv
│   │   │   ├── BVSP_cleaned_returns.csv
│   │   │   ├── FTSE_cleaned_returns.csv
│   │   │   ├── GDAXI_cleaned_returns.csv
│   │   │   ├── GSPC_cleaned_returns.csv
│   │   │   ├── N225_cleaned_returns.csv
│   │   │   └── NSEI_cleaned_returns.csv
│   │   ├── empirical_distributions/
│   │   │   ├── mfdl04_all_markets_empirical_distributions.csv
│   │   │   └── mfdl04_kernel_density_estimates.csv
│   │   ├── 000001_SS_processed_prices.csv
│   │   ├── 000001_SS_processed_returns.csv
│   │   ├── _AXJO_processed_prices.csv
│   │   ├── _AXJO_processed_returns.csv
│   │   ├── _BVSP_processed_prices.csv
│   │   ├── _BVSP_processed_returns.csv
│   │   ├── _FTSE_processed_prices.csv
│   │   ├── _FTSE_processed_returns.csv
│   │   ├── _GDAXI_processed_prices.csv
│   │   ├── _GDAXI_processed_returns.csv
│   │   ├── _GSPC_processed_prices.csv
│   │   ├── _GSPC_processed_returns.csv
│   │   ├── _N225_processed_prices.csv
│   │   ├── _N225_processed_returns.csv
│   │   ├── _NSEI_processed_prices.csv
│   │   ├── _NSEI_processed_returns.csv
│   │   ├── mfdl03_all_markets_cleaned_returns.csv
│   │   ├── mfdl03_all_markets_processed_prices.csv
│   │   ├── mfdl03_all_markets_processed_returns.csv
│   │   ├── mfdl03_cross_market_common_date_panel.csv
│   │   └── mfdl03_cross_market_union_calendar_panel.csv
│   └── raw/
│       ├── 000001_SS_daily_2010_2025.csv
│       ├── AXJO_daily_2010_2025.csv
│       ├── BVSP_daily_2010_2025.csv
│       ├── FTSE_daily_2010_2025.csv
│       ├── GDAXI_daily_2010_2025.csv
│       ├── GSPC_daily_2010_2025.csv
│       ├── N225_daily_2010_2025.csv
│       └── NSEI_daily_2010_2025.csv
├── docs/
│   └── section_10_09/
├── logs/
├── notebooks/
├── outputs/
│   ├── diagnostics/
│   ├── figures/
│   │   ├── interactive/
│   │   │   ├── figure_431_interactive_return_distributions.html
│   │   │   ├── figure_432_interactive_boxplots.html
│   │   │   ├── figure_433_interactive_mean_volatility.html
│   │   │   ├── figure_434_interactive_quantile_profiles.html
│   │   │   ├── figure_435_interactive_skewness_kurtosis.html
│   │   │   ├── figure_436_interactive_volatility_ranking.html
│   │   │   ├── figure_441_interactive_empirical_distributions.html
│   │   │   ├── figure_442_interactive_skewness_kurtosis.html
│   │   │   ├── figure_443_interactive_tail_probabilities.html
│   │   │   ├── figure_444_interactive_tail_exceedance_ratios.html
│   │   │   ├── figure_445_interactive_extreme_observations.html
│   │   │   ├── figure_446_interactive_normality_diagnostics.html
│   │   │   ├── mfdl04_455_var_comparison.html
│   │   │   ├── mfdl04_456_es_comparison.html
│   │   │   ├── mfdl04_457_var_es_relationship.html
│   │   │   ├── mfdl04_458_tail_exceedances.html
│   │   │   ├── mfdl04_459_es_rankings.html
│   │   │   ├── mfdl04_466_interactive_empirical_cdfs.html
│   │   │   ├── mfdl04_467_interactive_raw_quantiles.html
│   │   │   ├── mfdl04_468_interactive_standardised_quantiles.html
│   │   │   ├── mfdl04_469_interactive_wasserstein1_heatmap.html
│   │   │   ├── mfdl04_470_interactive_standardised_wasserstein2_heatmap.html
│   │   │   ├── mfdl04_476_interactive_rolling_volatility.html
│   │   │   ├── mfdl04_477_interactive_rolling_skewness.html
│   │   │   ├── mfdl04_478_interactive_rolling_kurtosis.html
│   │   │   ├── mfdl04_479_interactive_wasserstein_drift.html
│   │   │   ├── mfdl04_480_interactive_rolling_quantiles.html
│   │   │   ├── mfdl04_section47_excess_kurtosis.html
│   │   │   ├── mfdl04_section47_skewness.html
│   │   │   ├── mfdl04_section47_volatility.html
│   │   │   ├── mfdl04_section47_wasserstein_1_change.html
│   │   │   ├── mfdl04_section48_coexceed.html
│   │   │   ├── mfdl04_section48_pearson.html
│   │   │   ├── mfdl04_section48_spearman.html
│   │   │   ├── mfdl04_section49_market_volatility.html
│   │   │   ├── mfdl04_section49_wasserstein_distance.html
│   │   │   ├── mfdl05_section52_w1.html
│   │   │   └── mfdl05_section52_w2.html
│   │   ├── mfdl04_451_var_comparison.png
│   │   ├── mfdl04_452_es_comparison.png
│   │   ├── mfdl04_453_loss_distributions.png
│   │   ├── mfdl04_454_es_difference.png
│   │   ├── mfdl04_461_empirical_cdf_comparison.png
│   │   ├── mfdl04_462_raw_quantile_profiles.png
│   │   ├── mfdl04_463_standardised_quantile_profiles.png
│   │   ├── mfdl04_464_wasserstein1_distance_heatmap.png
│   │   ├── mfdl04_465_standardised_wasserstein2_heatmap.png
│   │   ├── mfdl04_471_rolling_annualised_volatility.png
│   │   ├── mfdl04_472_rolling_skewness.png
│   │   ├── mfdl04_473_rolling_excess_kurtosis.png
│   │   ├── mfdl04_474_wasserstein_distributional_drift.png
│   │   ├── mfdl04_475_rolling_lower_tail_quantiles.png
│   │   ├── mfdl04_comparative_empirical_return_distributions.png
│   │   ├── mfdl04_figure_431_cross_market_return_boxplots.png
│   │   ├── mfdl04_figure_432_mean_volatility_comparison.png
│   │   ├── mfdl04_figure_433_empirical_quantile_profiles.png
│   │   ├── mfdl04_figure_434_skewness_kurtosis_comparison.png
│   │   ├── mfdl04_section47_kurtosis.png
│   │   ├── mfdl04_section47_skewness.png
│   │   ├── mfdl04_section47_volatility.png
│   │   ├── mfdl04_section47_wasserstein1.png
│   │   ├── mfdl04_section48_coexceed.png
│   │   ├── mfdl04_section48_pearson.png
│   │   ├── mfdl04_section48_spearman.png
│   │   ├── mfdl04_section49_market_volatility.png
│   │   ├── mfdl04_section49_wasserstein_distance.png
│   │   ├── mfdl04_section_44_empirical_quantile_profiles.png
│   │   ├── mfdl04_section_44_empirical_vs_gaussian.png
│   │   ├── mfdl04_section_44_excess_kurtosis_comparison.png
│   │   ├── mfdl04_section_44_skewness_comparison.png
│   │   ├── mfdl04_section_44_skewness_kurtosis_map.png
│   │   ├── mfdl04_section_44_tail_exceedance_ratios.png
│   │   ├── mfdl05_section52_w1.png
│   │   ├── mfdl05_section52_w2.png
│   │   ├── mfdl05_section53_barycenter.html
│   │   ├── mfdl05_section53_market_distances.html
│   │   ├── mfdl05_section53_quantiles.png
│   │   ├── mfdl05_section54_barycenters.html
│   │   ├── mfdl05_section54_elbow.png
│   │   ├── mfdl05_section54_selection.html
│   │   ├── mfdl05_section54_silhouette.png
│   │   ├── mfdl05_section55_calinski_harabasz.html
│   │   ├── mfdl05_section55_calinski_harabasz.png
│   │   ├── mfdl05_section55_davies_bouldin.html
│   │   ├── mfdl05_section55_davies_bouldin.png
│   │   ├── mfdl05_section55_gap.html
│   │   ├── mfdl05_section55_gap.png
│   │   ├── mfdl05_section55_market_silhouette.html
│   │   ├── mfdl05_section55_mean_ARI.html
│   │   ├── mfdl05_section55_mean_ARI.png
│   │   ├── mfdl05_section55_silhouette.html
│   │   ├── mfdl05_section55_silhouette.png
│   │   ├── mfdl05_section55_within_dispersion.html
│   │   ├── mfdl05_section55_within_dispersion.png
│   │   ├── mfdl05_section56_barycenter_quantiles.html
│   │   ├── mfdl05_section56_barycenter_quantiles.png
│   │   ├── mfdl05_section56_cluster_distance.html
│   │   ├── mfdl05_section56_cluster_distance.png
│   │   ├── mfdl05_section56_tail_risk.html
│   │   └── mfdl05_section56_volatility_es.html
│   ├── forecasts/
│   ├── models/
│   ├── results/
│   ├── section_06_01/
│   │   ├── embeddings/
│   │   │   └── rolling_wasserstein_embeddings.npz
│   │   ├── figures/
│   │   │   ├── temporal_wasserstein_distance.png
│   │   │   └── temporal_wasserstein_interactive.html
│   │   ├── metadata/
│   │   │   ├── checksums.json
│   │   │   └── execution_metadata.json
│   │   └── tables/
│   │       ├── market_distribution_summary.csv
│   │       └── rolling_distribution_statistics.csv
│   ├── section_06_02/
│   │   ├── figures/
│   │   │   ├── Australia_change_detection.png
│   │   │   ├── Brazil_change_detection.png
│   │   │   ├── China_change_detection.png
│   │   │   ├── Germany_change_detection.png
│   │   │   ├── India_change_detection.png
│   │   │   ├── interactive_detection_dashboard.html
│   │   │   ├── Japan_change_detection.png
│   │   │   ├── United_Kingdom_change_detection.png
│   │   │   └── United_States_change_detection.png
│   │   ├── metadata/
│   │   │   ├── checksums.json
│   │   │   └── execution_metadata.json
│   │   └── tables/
│   │       ├── all_change_scores.csv
│   │       ├── candidate_change_events.csv
│   │       ├── evaluation_summary.csv
│   │       ├── score_diagnostics.csv
│   │       └── threshold_calibration.csv
│   ├── section_06_03/
│   │   ├── figures/
│   │   │   ├── Australia_segment_barycenters.png
│   │   │   ├── Australia_structural_breaks.png
│   │   │   ├── Brazil_segment_barycenters.png
│   │   │   ├── Brazil_structural_breaks.png
│   │   │   ├── China_segment_barycenters.png
│   │   │   ├── China_structural_breaks.png
│   │   │   ├── Germany_segment_barycenters.png
│   │   │   ├── Germany_structural_breaks.png
│   │   │   ├── India_segment_barycenters.png
│   │   │   ├── India_structural_breaks.png
│   │   │   ├── Japan_segment_barycenters.png
│   │   │   ├── Japan_structural_breaks.png
│   │   │   ├── structural_segmentation_dashboard.html
│   │   │   ├── United_Kingdom_segment_barycenters.png
│   │   │   ├── United_Kingdom_structural_breaks.png
│   │   │   ├── United_States_segment_barycenters.png
│   │   │   └── United_States_structural_breaks.png
│   │   ├── metadata/
│   │   │   ├── checksums.json
│   │   │   └── execution_metadata.json
│   │   ├── segments/
│   │   │   └── segment_barycenters.npz
│   │   └── tables/
│   │       ├── penalty_sensitivity.csv
│   │       ├── segment_assignments.csv
│   │       ├── segmentation_summary.csv
│   │       ├── structural_breakpoints.csv
│   │       └── structural_segments.csv
│   ├── section_06_04/
│   │   ├── bootstrap/
│   │   │   └── bootstrap_maximum_scores.npz
│   │   ├── figures/
│   │   │   ├── Australia_bootstrap_distribution.png
│   │   │   ├── bootstrap_threshold_dashboard.html
│   │   │   ├── Brazil_bootstrap_distribution.png
│   │   │   ├── China_bootstrap_distribution.png
│   │   │   ├── Germany_bootstrap_distribution.png
│   │   │   ├── India_bootstrap_distribution.png
│   │   │   ├── Japan_bootstrap_distribution.png
│   │   │   ├── threshold_comparison.png
│   │   │   ├── United_Kingdom_bootstrap_distribution.png
│   │   │   └── United_States_bootstrap_distribution.png
│   │   ├── metadata/
│   │   │   ├── checksums.json
│   │   │   └── execution_metadata.json
│   │   └── tables/
│   │       ├── block_length_sensitivity.csv
│   │       ├── bootstrap_calibration.csv
│   │       ├── evaluation_horizon_exceedances.csv
│   │       ├── primary_evaluation.csv
│   │       ├── primary_thresholds.csv
│   │       ├── score_autocorrelation.csv
│   │       └── sensitivity_summary.csv
│   ├── section_06_05/
│   │   ├── figures/
│   │   │   ├── 01_transition_matrices.png
│   │   │   ├── 02_entropy_rate_comparison.png
│   │   │   ├── 03_stationary_distribution.png
│   │   │   └── 04_regime_persistence.png
│   │   ├── interactive/
│   │   │   ├── 01_transition_probability_dashboard.html
│   │   │   ├── 02_entropy_comparison.html
│   │   │   └── 03_multi_step_regime_dynamics.html
│   │   ├── metadata/
│   │   │   ├── output_checksums.csv
│   │   │   └── section_06_05_execution_metadata.json
│   │   ├── models/
│   │   │   └── calibrated_regime_barycenters.npz
│   │   └── tables/
│   │       ├── chapman_kolmogorov_diagnostics.csv
│   │       ├── complete_run_summary.csv
│   │       ├── cross_market_comparison.csv
│   │       ├── evaluation_transition_summary.csv
│   │       ├── multi_step_transition_probabilities.csv
│   │       ├── observed_regime_runs.csv
│   │       ├── regime_barycenter_characteristics.csv
│   │       ├── regime_dynamics.csv
│   │       ├── regime_state_assignments.csv
│   │       ├── regularization_sensitivity.csv
│   │       ├── stationary_distributions.csv
│   │       ├── transition_matrices_long.csv
│   │       └── transition_summary.csv
│   ├── section_06_06/
│   │   ├── figures/
│   │   │   ├── 01_entropy_confidence_intervals.png
│   │   │   ├── 02_persistence_regime_0.png
│   │   │   ├── 02_persistence_regime_1.png
│   │   │   ├── 02_persistence_regime_2.png
│   │   │   ├── 03_uncertainty_Australia.png
│   │   │   ├── 03_uncertainty_Brazil.png
│   │   │   ├── 03_uncertainty_China.png
│   │   │   ├── 03_uncertainty_Germany.png
│   │   │   ├── 03_uncertainty_India.png
│   │   │   ├── 03_uncertainty_Japan.png
│   │   │   ├── 03_uncertainty_United_Kingdom.png
│   │   │   ├── 03_uncertainty_United_States.png
│   │   │   └── 04_block_length_sensitivity.png
│   │   ├── interactive/
│   │   │   ├── 01_entropy_uncertainty.html
│   │   │   └── 02_transition_uncertainty.html
│   │   ├── metadata/
│   │   │   ├── output_checksums.csv
│   │   │   └── section_06_06_execution_metadata.json
│   │   ├── models/
│   │   │   ├── bootstrap_draws_Australia.npz
│   │   │   ├── bootstrap_draws_Brazil.npz
│   │   │   ├── bootstrap_draws_China.npz
│   │   │   ├── bootstrap_draws_Germany.npz
│   │   │   ├── bootstrap_draws_India.npz
│   │   │   ├── bootstrap_draws_Japan.npz
│   │   │   ├── bootstrap_draws_United_Kingdom.npz
│   │   │   └── bootstrap_draws_United_States.npz
│   │   └── tables/
│   │       ├── block_length_sensitivity.csv
│   │       ├── bootstrap_reliability_diagnostics.csv
│   │       ├── cross_market_duration_uncertainty.csv
│   │       ├── cross_market_entropy_uncertainty.csv
│   │       ├── cross_market_persistence_uncertainty.csv
│   │       ├── cross_market_stationary_uncertainty.csv
│   │       ├── entropy_block_length_sensitivity.csv
│   │       ├── entropy_confidence_intervals.csv
│   │       ├── primary_entropy_intervals.csv
│   │       ├── primary_regime_intervals.csv
│   │       ├── primary_transition_intervals.csv
│   │       ├── regime_metric_confidence_intervals.csv
│   │       └── transition_probability_confidence_intervals.csv
│   ├── section_06_07/
│   │   ├── figures/
│   │   │   ├── 01_cross_market_ari.png
│   │   │   ├── 02_regime_count_sensitivity.png
│   │   │   ├── 03_block_length_sensitivity.png
│   │   │   ├── 04_cluster_recovery_heatmap.png
│   │   │   └── 05_centroid_displacement.png
│   │   ├── interactive/
│   │   │   ├── 01_robustness_dashboard.html
│   │   │   ├── 02_bootstrap_distributions.html
│   │   │   └── 03_cluster_recovery.html
│   │   ├── metadata/
│   │   │   ├── output_checksums.csv
│   │   │   └── section_06_07_execution_metadata.json
│   │   ├── models/
│   │   │   ├── reference_centers_k2.npz
│   │   │   ├── reference_centers_k3.npz
│   │   │   ├── reference_centers_k4.npz
│   │   │   └── reference_centers_k5.npz
│   │   └── tables/
│   │       ├── block_length_sensitivity.csv
│   │       ├── bootstrap_stability_replications.csv
│   │       ├── bootstrap_stability_summary.csv
│   │       ├── centroid_displacement_replications.csv
│   │       ├── centroid_displacement_summary.csv
│   │       ├── cluster_recovery_replications.csv
│   │       ├── cluster_recovery_summary.csv
│   │       ├── cross_market_robustness.csv
│   │       ├── initialisation_sensitivity.csv
│   │       ├── initialisation_summary.csv
│   │       ├── primary_cluster_recovery.csv
│   │       ├── primary_model_stability.csv
│   │       ├── reference_model_comparison.csv
│   │       ├── regime_count_sensitivity.csv
│   │       └── regime_occupancy.csv
│   ├── section_06_08/
│   │   ├── figures/
│   │   │   ├── 01_pooled_transition_matrix.png
│   │   │   ├── 02_aggregate_brier_scores.png
│   │   │   ├── 03_market_brier_skill.png
│   │   │   ├── 04_bootstrap_confidence_intervals.png
│   │   │   ├── 05_interactive_transition_matrix.html
│   │   │   ├── 06_interactive_model_comparison.html
│   │   │   ├── 07_probability_forecasts_Australia.html
│   │   │   ├── 07_probability_forecasts_Brazil.html
│   │   │   ├── 07_probability_forecasts_China.html
│   │   │   ├── 07_probability_forecasts_Germany.html
│   │   │   ├── 07_probability_forecasts_India.html
│   │   │   ├── 07_probability_forecasts_Japan.html
│   │   │   ├── 07_probability_forecasts_United_Kingdom.html
│   │   │   └── 07_probability_forecasts_United_States.html
│   │   ├── metadata/
│   │   │   ├── artifact_checksums.csv
│   │   │   └── section_06_08_execution_metadata.json
│   │   ├── models/
│   │   │   └── regime_forecasting_models.json
│   │   └── tables/
│   │       ├── aggregate_model_performance.csv
│   │       ├── bootstrap_block_sensitivity.csv
│   │       ├── confusion_matrices.csv
│   │       ├── market_forecast_performance.csv
│   │       ├── out_of_sample_forecasts.csv
│   │       ├── paired_block_bootstrap.csv
│   │       └── transition_probabilities.csv
│   ├── section_06_09/
│   │   ├── figures/
│   │   │   ├── 01_regime_quantile_functions.png
│   │   │   ├── 02_cross_market_es95.png
│   │   │   ├── 03_stress_sensitivity.png
│   │   │   ├── 04_tail_concentration.png
│   │   │   ├── 05_es_bootstrap_intervals.png
│   │   │   ├── 06_interactive_regime_quantiles.html
│   │   │   ├── 07_interactive_stress_sensitivity.html
│   │   │   └── 08_interactive_risk_association.html
│   │   ├── metadata/
│   │   │   ├── artifact_checksums.csv
│   │   │   └── section_06_09_execution_metadata.json
│   │   ├── models/
│   │   │   └── distributional_stress_parameters.json
│   │   └── tables/
│   │       ├── calibrated_barycenter_risk.csv
│   │       ├── cross_market_risk_comparison.csv
│   │       ├── distributional_risk_association.csv
│   │       ├── regime_conditioned_risk.csv
│   │       ├── risk_block_bootstrap.csv
│   │       ├── rolling_distributional_risk.csv
│   │       ├── stress_scenario_summary.csv
│   │       ├── tail_concentration_summary.csv
│   │       ├── wasserstein_stress_scenarios.csv
│   │       └── wasserstein_tail_decomposition.csv
│   ├── section_06_10/
│   │   ├── figures/
│   │   │   ├── ambiguity_radii.png
│   │   │   ├── cross_market_robust_es.html
│   │   │   ├── optimal_exposure_sensitivity.png
│   │   │   └── robust_es_sensitivity.png
│   │   ├── metadata/
│   │   │   ├── artifact_checksums.json
│   │   │   └── section_06_10_execution_metadata.json
│   │   ├── models/
│   │   │   └── distributionally_robust_model.json
│   │   └── tables/
│   │       ├── calibration_wasserstein_distances.csv
│   │       ├── chronological_robust_evaluation.csv
│   │       ├── computational_verification.csv
│   │       ├── cross_market_robust_summary.csv
│   │       ├── regime_ambiguity_radii.csv
│   │       ├── regime_robust_summary.csv
│   │       └── robust_regime_optimization.csv
│   ├── section_07_01/
│   │   ├── figures/
│   │   │   ├── calibrated_regime_barycenters.png
│   │   │   ├── evaluation_assignment_margins.html
│   │   │   └── evaluation_change_exceedance_rates.png
│   │   ├── metadata/
│   │   │   ├── checksum_manifest.csv
│   │   │   └── section_07_01_execution_metadata.json
│   │   ├── models/
│   │   └── tables/
│   │       ├── chronological_sample_validation.csv
│   │       ├── detection_event_summary.csv
│   │       ├── distributional_change_events.csv
│   │       ├── initial_windows_without_change_scores.csv
│   │       ├── integrated_regime_detection_panel.csv
│   │       ├── market_regime_detection_summary.csv
│   │       ├── missing_change_score_diagnostics.csv
│   │       ├── regime_conditioned_diagnostics.csv
│   │       ├── regime_occupancy_probabilities.csv
│   │       └── regime_transition_events.csv
│   ├── section_07_02/
│   │   ├── figures/
│   │   │   ├── block_length_sensitivity.png
│   │   │   ├── evaluation_exceedance_rates.png
│   │   │   ├── interactive_structural_change_detection.html
│   │   │   ├── structural_change_Australia.png
│   │   │   ├── structural_change_Brazil.png
│   │   │   ├── structural_change_China.png
│   │   │   ├── structural_change_Germany.png
│   │   │   ├── structural_change_India.png
│   │   │   ├── structural_change_Japan.png
│   │   │   ├── structural_change_United Kingdom.png
│   │   │   └── structural_change_United States.png
│   │   ├── metadata/
│   │   │   ├── section_07_02_execution_metadata.json
│   │   │   └── section_07_02_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── structural_change_detector_parameters.json
│   │   └── tables/
│   │       ├── aggregate_structural_change_summary.csv
│   │       ├── calibrated_structural_change_thresholds.csv
│   │       ├── evaluation_market_summary.csv
│   │       ├── evaluation_structural_change_events.csv
│   │       ├── market_structural_change_summary.csv
│   │       ├── single_vs_multiscale_detector_comparison.csv
│   │       ├── structural_change_events.csv
│   │       └── wasserstein_structural_change_scores.csv
│   ├── section_07_03/
│   │   ├── figures/
│   │   │   ├── interactive_structural_segmentation.html
│   │   │   ├── market_breakpoint_counts.png
│   │   │   ├── penalty_sensitivity.png
│   │   │   ├── segment_barycenters_Australia.png
│   │   │   ├── segment_barycenters_Brazil.png
│   │   │   ├── segment_barycenters_China.png
│   │   │   ├── segment_barycenters_Germany.png
│   │   │   ├── segment_barycenters_India.png
│   │   │   ├── segment_barycenters_Japan.png
│   │   │   ├── segment_barycenters_United Kingdom.png
│   │   │   └── segment_barycenters_United States.png
│   │   ├── metadata/
│   │   │   ├── section_07_03_execution_metadata.json
│   │   │   └── section_07_03_sha256_checksums.csv
│   │   ├── models/
│   │   │   ├── segmentation_model_parameters.json
│   │   │   └── structural_segment_barycenters.npz
│   │   └── tables/
│   │       ├── aggregate_penalty_sensitivity.csv
│   │       ├── calibrated_segmentation_penalties.csv
│   │       ├── computational_verification.csv
│   │       ├── cross_market_breakpoint_calendar.csv
│   │       ├── market_segmentation_summary.csv
│   │       ├── optimal_structural_breakpoints.csv
│   │       ├── optimal_structural_segments.csv
│   │       └── penalty_sensitivity.csv
│   ├── section_07_04/
│   │   ├── figures/
│   │   │   ├── cusum_monitoring_Australia.png
│   │   │   ├── cusum_monitoring_Brazil.png
│   │   │   ├── cusum_monitoring_China.png
│   │   │   ├── cusum_monitoring_Germany.png
│   │   │   ├── cusum_monitoring_India.png
│   │   │   ├── cusum_monitoring_Japan.png
│   │   │   ├── cusum_monitoring_United Kingdom.png
│   │   │   ├── cusum_monitoring_United States.png
│   │   │   ├── interactive_cusum_Australia.html
│   │   │   ├── interactive_cusum_Brazil.html
│   │   │   ├── interactive_cusum_China.html
│   │   │   ├── interactive_cusum_Germany.html
│   │   │   ├── interactive_cusum_India.html
│   │   │   ├── interactive_cusum_Japan.html
│   │   │   ├── interactive_cusum_United Kingdom.html
│   │   │   ├── interactive_cusum_United States.html
│   │   │   ├── market_alarm_counts.png
│   │   │   ├── reference_barycenters.png
│   │   │   ├── synthetic_detection_delay.png
│   │   │   └── synthetic_detection_performance.png
│   │   ├── metadata/
│   │   │   ├── section_07_04_execution_metadata.json
│   │   │   └── section_07_04_sha256_checksums.csv
│   │   ├── models/
│   │   │   ├── reference_wasserstein_barycenters.npz
│   │   │   └── sequential_detector_parameters.json
│   │   └── tables/
│   │       ├── aggregate_control_limit_sensitivity.csv
│   │       ├── alarm_interarrival_diagnostics.csv
│   │       ├── calibrated_cusum_control_limits.csv
│   │       ├── computational_verification.csv
│   │       ├── control_limit_sensitivity.csv
│   │       ├── cross_market_alarm_calendar.csv
│   │       ├── market_monitoring_summary.csv
│   │       ├── reference_distribution_statistics.csv
│   │       ├── sequential_alarm_events.csv
│   │       ├── sequential_monitoring_panel.csv
│   │       ├── synthetic_detection_experiments.csv
│   │       └── synthetic_detection_summary.csv
│   ├── section_07_05/
│   │   ├── figures/
│   │   │   ├── hazard_Australia.png
│   │   │   ├── hazard_Brazil.png
│   │   │   ├── hazard_China.png
│   │   │   ├── hazard_Germany.png
│   │   │   ├── hazard_India.png
│   │   │   ├── hazard_Japan.png
│   │   │   ├── hazard_United Kingdom.png
│   │   │   ├── hazard_United States.png
│   │   │   ├── interactive_survival_curves.html
│   │   │   ├── persistence_heatmap.html
│   │   │   ├── survival_Australia_calibration.png
│   │   │   ├── survival_Australia_evaluation.png
│   │   │   ├── survival_Brazil_calibration.png
│   │   │   ├── survival_Brazil_evaluation.png
│   │   │   ├── survival_China_calibration.png
│   │   │   ├── survival_China_evaluation.png
│   │   │   ├── survival_Germany_calibration.png
│   │   │   ├── survival_Germany_evaluation.png
│   │   │   ├── survival_India_calibration.png
│   │   │   ├── survival_India_evaluation.png
│   │   │   ├── survival_Japan_calibration.png
│   │   │   ├── survival_Japan_evaluation.png
│   │   │   ├── survival_United Kingdom_calibration.png
│   │   │   ├── survival_United Kingdom_evaluation.png
│   │   │   ├── survival_United States_calibration.png
│   │   │   └── survival_United States_evaluation.png
│   │   ├── metadata/
│   │   │   ├── section_07_05_execution_metadata.json
│   │   │   └── section_07_05_sha256_checksums.csv
│   │   ├── models/
│   │   └── tables/
│   │       ├── censoring_diagnostics.csv
│   │       ├── computational_verification.csv
│   │       ├── cross_market_persistence_comparison.csv
│   │       ├── geometric_duration_benchmark.csv
│   │       ├── kaplan_meier_survival.csv
│   │       ├── regime_duration_summary.csv
│   │       ├── regime_persistence_probabilities.csv
│   │       ├── regime_spells.csv
│   │       └── rmst_block_bootstrap.csv
│   ├── section_07_06/
│   │   ├── figures/
│   │   │   ├── detection_delay_curves.png
│   │   │   ├── detection_power_curves.png
│   │   │   ├── false_alarm_probability.png
│   │   │   ├── historical_monitoring_Australia.html
│   │   │   ├── historical_monitoring_Brazil.html
│   │   │   ├── historical_monitoring_China.html
│   │   │   ├── historical_monitoring_Germany.html
│   │   │   ├── historical_monitoring_India.html
│   │   │   ├── historical_monitoring_Japan.html
│   │   │   ├── historical_monitoring_United Kingdom.html
│   │   │   ├── historical_monitoring_United States.html
│   │   │   └── interactive_detection_power.html
│   │   ├── metadata/
│   │   │   ├── section_07_06_execution_metadata.json
│   │   │   └── section_07_06_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── detection_performance_parameters.json
│   │   └── tables/
│   │       ├── calibrated_control_limits.csv
│   │       ├── computational_verification.csv
│   │       ├── cross_market_detection_performance.csv
│   │       ├── detection_delay_distribution.csv
│   │       ├── detection_performance.csv
│   │       ├── false_alarm_summary.csv
│   │       ├── historical_alarm_events.csv
│   │       ├── historical_alarm_summary.csv
│   │       ├── historical_monitoring_panel.csv
│   │       ├── null_false_alarm_performance.csv
│   │       └── simulation_replication_outcomes.csv
│   ├── section_07_07/
│   │   ├── figures/
│   │   │   ├── calibration_global_intensity.png
│   │   │   ├── calibration_synchronization_heatmap.png
│   │   │   ├── evaluation_global_intensity.png
│   │   │   ├── evaluation_synchronization_heatmap.png
│   │   │   ├── evaluation_synchronization_network.html
│   │   │   └── interactive_synchronization_heatmap.html
│   │   ├── metadata/
│   │   │   ├── section_07_07_execution_metadata.json
│   │   │   └── section_07_07_sha256_checksums.csv
│   │   └── tables/
│   │       ├── calendar_alignment_summary.csv
│   │       ├── calibration_aligned_event_panel.csv
│   │       ├── calibration_evaluation_comparison.csv
│   │       ├── calibration_jaccard_matrix.csv
│   │       ├── calibration_lift_matrix.csv
│   │       ├── calibration_phi_matrix.csv
│   │       ├── computational_verification.csv
│   │       ├── evaluation_aligned_event_panel.csv
│   │       ├── evaluation_jaccard_matrix.csv
│   │       ├── evaluation_lift_matrix.csv
│   │       ├── evaluation_phi_matrix.csv
│   │       ├── exploratory_best_lags.csv
│   │       ├── global_intensity_summary.csv
│   │       ├── global_synchronization_intensity.csv
│   │       ├── lead_lag_correlations.csv
│   │       ├── monthly_transition_observations.csv
│   │       ├── network_degrees.csv
│   │       ├── pairwise_synchronization.csv
│   │       ├── regime_transition_events.csv
│   │       └── significant_network_edges.csv
│   ├── section_07_08/
│   │   ├── figures/
│   │   │   ├── benchmark_evaluation_alarm_rates.png
│   │   │   ├── cross_method_jaccard_agreement.png
│   │   │   ├── interactive_benchmark_alarm_rates.html
│   │   │   ├── interactive_synthetic_shift_sensitivity.html
│   │   │   └── synthetic_shift_detection_sensitivity.png
│   │   ├── metadata/
│   │   │   ├── section_07_08_execution_metadata.json
│   │   │   └── section_07_08_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── benchmark_detector_parameters.json
│   │   └── tables/
│   │       ├── aggregate_benchmark_performance.csv
│   │       ├── aggregate_detection_agreement.csv
│   │       ├── benchmark_calibrated_thresholds.csv
│   │       ├── benchmark_detection_panel.csv
│   │       ├── computational_verification.csv
│   │       ├── cross_method_detection_agreement.csv
│   │       ├── evaluation_benchmark_performance.csv
│   │       ├── market_benchmark_performance.csv
│   │       ├── synthetic_shift_experiments.csv
│   │       └── synthetic_shift_summary.csv
│   ├── section_07_09/
│   │   ├── figures/
│   │   │   ├── bootstrap_alarm_rate_uncertainty.png
│   │   │   ├── bootstrap_threshold_uncertainty.png
│   │   │   ├── interactive_bootstrap_robustness.html
│   │   │   ├── interactive_market_robustness.html
│   │   │   ├── interactive_threshold_sensitivity.html
│   │   │   ├── threshold_detection_agreement.png
│   │   │   └── threshold_sensitivity.png
│   │   ├── metadata/
│   │   │   ├── section_07_09_execution_metadata.json
│   │   │   └── section_07_09_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── robustness_analysis_parameters.json
│   │   └── tables/
│   │       ├── aggregate_bootstrap_robustness.csv
│   │       ├── aggregate_detection_agreement.csv
│   │       ├── aggregate_threshold_sensitivity.csv
│   │       ├── alarm_rate_sensitivity.csv
│   │       ├── block_length_sensitivity.csv
│   │       ├── bootstrap_threshold_draws.csv.gz
│   │       ├── bootstrap_threshold_uncertainty.csv
│   │       ├── chronological_validation.csv
│   │       ├── computational_verification.csv
│   │       ├── detection_agreement_sensitivity.csv
│   │       ├── market_robustness_summary.csv
│   │       ├── method_robustness_summary.csv
│   │       ├── skipped_specifications.csv
│   │       └── threshold_sensitivity.csv
│   ├── section_07_10/
│   │   ├── figures/
│   │   │   ├── evaluation_regime_occupancy.png
│   │   │   ├── integrated_alarm_frequency.png
│   │   │   ├── interactive_benchmark_comparison.html
│   │   │   ├── interactive_detection_event_calendar.html
│   │   │   ├── interactive_regime_timeline.html
│   │   │   └── structural_transition_agreement.png
│   │   ├── metadata/
│   │   │   ├── section_07_10_execution_metadata.json
│   │   │   └── section_07_10_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── integrated_pipeline_parameters.json
│   │   └── tables/
│   │       ├── benchmark_evaluation_summary.csv
│   │       ├── benchmark_robustness_summary.csv
│   │       ├── chapter_07_artifact_inventory.csv
│   │       ├── chapter_07_artifact_summary.csv
│   │       ├── chronological_validation.csv
│   │       ├── computational_verification.csv
│   │       ├── evaluation_detection_summary.csv
│   │       ├── integrated_detection_event_calendar.csv
│   │       ├── integrated_regime_detection_panel.csv
│   │       ├── market_detection_summary.csv
│   │       ├── observed_regime_runs.csv
│   │       ├── regime_duration_summary.csv
│   │       └── regime_occupancy_probabilities.csv
│   ├── section_08_01/
│   │   ├── figures/
│   │   │   ├── figure_08_01_rolling_volatility.png
│   │   │   ├── figure_08_02_market_volatility.png
│   │   │   └── figure_08_03_interactive_volatility.html
│   │   ├── metadata/
│   │   │   ├── section_08_01_execution_metadata.json
│   │   │   └── section_08_01_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── volatility_data_configuration.json
│   │   └── tables/
│   │       ├── chronological_sample_boundaries.csv
│   │       ├── computational_verification.csv
│   │       ├── forecast_target_availability.csv
│   │       ├── integrated_volatility_modelling_panel.csv
│   │       ├── market_volatility_summary.csv
│   │       └── regime_conditioned_volatility.csv
│   ├── section_08_02/
│   │   ├── figures/
│   │   │   ├── arch_forecast_Australia.png
│   │   │   ├── arch_forecast_Brazil.png
│   │   │   ├── arch_forecast_China.png
│   │   │   ├── arch_forecast_Germany.png
│   │   │   ├── arch_forecast_India.png
│   │   │   ├── arch_forecast_Japan.png
│   │   │   ├── arch_forecast_United_Kingdom.png
│   │   │   ├── arch_forecast_United_States.png
│   │   │   ├── arch_persistence_by_market.png
│   │   │   ├── arch_qlike_by_market.png
│   │   │   └── interactive_arch_volatility_forecasts.html
│   │   ├── metadata/
│   │   │   ├── section_08_02_execution_metadata.json
│   │   │   └── section_08_02_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── arch_model_parameters.json
│   │   └── tables/
│   │       ├── arch_aggregate_forecast_performance.csv
│   │       ├── arch_candidate_model_comparison.csv
│   │       ├── arch_estimated_parameters.csv
│   │       ├── arch_lm_diagnostics.csv
│   │       ├── arch_market_forecast_performance.csv
│   │       ├── arch_one_step_forecasts.csv
│   │       ├── arch_regime_forecast_performance.csv
│   │       ├── arch_selected_model_summary.csv
│   │       └── computational_verification.csv
│   ├── section_08_03/
│   │   ├── figures/
│   │   │   ├── arch_vs_garch_qlike.png
│   │   │   ├── garch_forecast_Australia.png
│   │   │   ├── garch_forecast_Brazil.png
│   │   │   ├── garch_forecast_China.png
│   │   │   ├── garch_forecast_Germany.png
│   │   │   ├── garch_forecast_India.png
│   │   │   ├── garch_forecast_Japan.png
│   │   │   ├── garch_forecast_United_Kingdom.png
│   │   │   ├── garch_forecast_United_States.png
│   │   │   ├── garch_mse_skill_by_market.png
│   │   │   ├── garch_persistence_by_market.png
│   │   │   └── interactive_garch_volatility_forecasts.html
│   │   ├── metadata/
│   │   │   ├── section_08_03_execution_metadata.json
│   │   │   └── section_08_03_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── garch_model_parameters.json
│   │   └── tables/
│   │       ├── arch_garch_forecast_comparison.csv
│   │       ├── arch_garch_paired_forecasts.csv
│   │       ├── computational_verification.csv
│   │       ├── garch_aggregate_forecast_performance.csv
│   │       ├── garch_candidate_model_comparison.csv
│   │       ├── garch_estimated_parameters.csv
│   │       ├── garch_market_forecast_performance.csv
│   │       ├── garch_one_step_forecasts.csv
│   │       ├── garch_regime_forecast_performance.csv
│   │       ├── garch_residual_diagnostics.csv
│   │       └── garch_selected_model_summary.csv
│   ├── section_08_04/
│   │   ├── figures/
│   │   │   ├── aggregate_qlike_comparison.png
│   │   │   ├── asymmetry_coefficients.png
│   │   │   ├── interactive_asymmetric_volatility.html
│   │   │   ├── market_qlike_comparison.png
│   │   │   ├── news_impact_Australia.png
│   │   │   ├── news_impact_Brazil.png
│   │   │   ├── news_impact_China.png
│   │   │   ├── news_impact_Germany.png
│   │   │   ├── news_impact_India.png
│   │   │   ├── news_impact_Japan.png
│   │   │   ├── news_impact_United_Kingdom.png
│   │   │   └── news_impact_United_States.png
│   │   ├── metadata/
│   │   │   ├── section_08_04_execution_metadata.json
│   │   │   └── section_08_04_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── asymmetric_model_parameters.json
│   │   └── tables/
│   │       ├── aggregate_forecast_performance.csv
│   │       ├── asymmetric_candidate_comparison.csv
│   │       ├── asymmetric_estimated_parameters.csv
│   │       ├── asymmetric_one_step_forecasts.csv
│   │       ├── asymmetry_significance_tests.csv
│   │       ├── calibration_selected_models.csv
│   │       ├── computational_verification.csv
│   │       ├── garch_benchmark_comparison.csv
│   │       ├── market_forecast_performance.csv
│   │       ├── model_estimation_failures.csv
│   │       ├── news_impact_curve_data.csv
│   │       ├── regime_forecast_performance.csv
│   │       └── volatility_persistence_summary.csv
│   ├── section_08_05/
│   │   ├── figures/
│   │   │   ├── aggregate_qlike_comparison.png
│   │   │   ├── Australia_regime_forecast.html
│   │   │   ├── Brazil_regime_forecast.html
│   │   │   ├── China_regime_forecast.html
│   │   │   ├── Germany_regime_forecast.html
│   │   │   ├── India_regime_forecast.html
│   │   │   ├── interactive_qlike_comparison.html
│   │   │   ├── interactive_regime_volatility.html
│   │   │   ├── Japan_regime_forecast.html
│   │   │   ├── regime_conditioned_volatility.png
│   │   │   ├── United_Kingdom_regime_forecast.html
│   │   │   └── United_States_regime_forecast.html
│   │   ├── metadata/
│   │   │   ├── section_08_05_execution_metadata.json
│   │   │   └── section_08_05_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── regime_volatility_parameters.json
│   │   └── tables/
│   │       ├── aggregate_forecast_performance.csv
│   │       ├── calibration_selected_regime_models.csv
│   │       ├── chronological_sample_validation.csv
│   │       ├── computational_verification.csv
│   │       ├── garch_benchmark_comparison.csv
│   │       ├── market_forecast_performance.csv
│   │       ├── regime_conditioned_calibration_statistics.csv
│   │       ├── regime_conditioned_one_step_forecasts.csv
│   │       ├── regime_forecast_performance.csv
│   │       └── regime_model_calibration_results.csv
│   ├── section_08_06/
│   │   ├── figures/
│   │   │   ├── Australia_w2_distance.png
│   │   │   ├── Australia_wasserstein_forecast.html
│   │   │   ├── Brazil_w2_distance.png
│   │   │   ├── Brazil_wasserstein_forecast.html
│   │   │   ├── China_w2_distance.png
│   │   │   ├── China_wasserstein_forecast.html
│   │   │   ├── Germany_w2_distance.png
│   │   │   ├── Germany_wasserstein_forecast.html
│   │   │   ├── India_w2_distance.png
│   │   │   ├── India_wasserstein_forecast.html
│   │   │   ├── interactive_coefficient_heatmap.html
│   │   │   ├── interactive_wasserstein_qlike.html
│   │   │   ├── Japan_w2_distance.png
│   │   │   ├── Japan_wasserstein_forecast.html
│   │   │   ├── United_Kingdom_w2_distance.png
│   │   │   ├── United_Kingdom_wasserstein_forecast.html
│   │   │   ├── United_States_w2_distance.png
│   │   │   ├── United_States_wasserstein_forecast.html
│   │   │   └── wasserstein_model_qlike_comparison.png
│   │   ├── metadata/
│   │   │   ├── section_08_06_execution_metadata.json
│   │   │   └── section_08_06_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── wasserstein_volatility_parameters.json
│   │   └── tables/
│   │       ├── aggregate_forecast_performance.csv
│   │       ├── calibration_selected_wasserstein_models.csv
│   │       ├── chronological_sample_validation.csv
│   │       ├── computational_verification.csv
│   │       ├── incremental_wasserstein_feature_comparison.csv
│   │       ├── market_forecast_performance.csv
│   │       ├── regime_benchmark_comparison.csv
│   │       ├── regime_forecast_performance.csv
│   │       ├── wasserstein_distributional_features.csv
│   │       ├── wasserstein_estimated_coefficients.csv
│   │       ├── wasserstein_feature_diagnostics.csv
│   │       ├── wasserstein_forecasting_feature_panel.csv
│   │       ├── wasserstein_model_validation_results.csv
│   │       └── wasserstein_one_step_forecasts.csv
│   ├── section_08_07/
│   │   ├── figures/
│   │   │   ├── Australia_dynamic_forecasts.html
│   │   │   ├── Australia_parameter_stability.png
│   │   │   ├── Brazil_dynamic_forecasts.html
│   │   │   ├── Brazil_parameter_stability.png
│   │   │   ├── China_dynamic_forecasts.html
│   │   │   ├── China_parameter_stability.png
│   │   │   ├── forecast_strategy_qlike.png
│   │   │   ├── Germany_dynamic_forecasts.html
│   │   │   ├── Germany_parameter_stability.png
│   │   │   ├── India_dynamic_forecasts.html
│   │   │   ├── India_parameter_stability.png
│   │   │   ├── interactive_qlike_differential.html
│   │   │   ├── interactive_strategy_comparison.html
│   │   │   ├── Japan_dynamic_forecasts.html
│   │   │   ├── Japan_parameter_stability.png
│   │   │   ├── United_Kingdom_dynamic_forecasts.html
│   │   │   ├── United_Kingdom_parameter_stability.png
│   │   │   ├── United_States_dynamic_forecasts.html
│   │   │   └── United_States_parameter_stability.png
│   │   ├── metadata/
│   │   │   ├── section_08_07_execution_metadata.json
│   │   │   └── section_08_07_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── dynamic_volatility_parameters.json
│   │   └── tables/
│   │       ├── aggregate_dynamic_vs_fixed_comparison.csv
│   │       ├── aggregate_forecast_performance.csv
│   │       ├── computational_verification.csv
│   │       ├── dynamic_coefficient_history.csv
│   │       ├── dynamic_volatility_forecasts.csv
│   │       ├── dynamic_vs_fixed_comparison.csv
│   │       ├── market_forecast_performance.csv
│   │       ├── model_recalibration_history.csv
│   │       ├── parameter_stability_summary.csv
│   │       ├── recalibration_summary.csv
│   │       └── regime_forecast_performance.csv
│   ├── section_08_08/
│   │   ├── figures/
│   │   │   ├── forecast_qlike_ranking.png
│   │   │   ├── interactive_forecast_ranking.html
│   │   │   ├── interactive_qlike_differentials.html
│   │   │   └── regime_forecast_performance.png
│   │   ├── metadata/
│   │   │   ├── section_08_08_execution_metadata.json
│   │   │   └── section_08_08_sha256_checksums.csv
│   │   ├── models/
│   │   └── tables/
│   │       ├── aggregate_forecast_evaluation.csv
│   │       ├── aggregate_regime_evaluation.csv
│   │       ├── block_bootstrap_confidence_intervals.csv
│   │       ├── computational_verification.csv
│   │       ├── diebold_mariano_tests.csv
│   │       ├── market_forecast_evaluation.csv
│   │       ├── qlike_significance_summary.csv
│   │       ├── regime_forecast_evaluation.csv
│   │       ├── wasserstein_feature_comparisons.csv
│   │       └── wasserstein_feature_summary.csv
│   ├── section_08_09/
│   │   ├── figures/
│   │   │   ├── figure_01_subperiod_qlike.png
│   │   │   ├── figure_02_extreme_return_sensitivity.png
│   │   │   ├── figure_03_hac_sensitivity.png
│   │   │   ├── figure_04_leave_one_market_out.png
│   │   │   ├── figure_05_ranking_stability.png
│   │   │   ├── interactive_feature_sensitivity.html
│   │   │   └── interactive_subperiod_robustness.html
│   │   ├── metadata/
│   │   │   ├── section_08_09_execution_metadata.json
│   │   │   └── section_08_09_sha256_checksums.csv
│   │   └── tables/
│   │       ├── chronological_subperiod_boundaries.csv
│   │       ├── comparison_definitions.csv
│   │       ├── computational_verification.csv
│   │       ├── cross_market_robustness.csv
│   │       ├── extreme_return_sensitivity.csv
│   │       ├── extreme_return_thresholds.csv
│   │       ├── extreme_robustness_summary.csv
│   │       ├── forecast_alignment_summary.csv
│   │       ├── hac_bandwidth_sensitivity.csv
│   │       ├── hac_sensitivity_summary.csv
│   │       ├── leave_one_market_out.csv
│   │       ├── model_ranking_stability.csv
│   │       ├── paired_extreme_comparisons.csv
│   │       ├── paired_regime_comparisons.csv
│   │       ├── paired_subperiod_comparisons.csv
│   │       ├── ranking_correlation_matrix.csv
│   │       ├── regime_forecast_performance.csv
│   │       ├── regime_robustness_summary.csv
│   │       ├── subperiod_forecast_performance.csv
│   │       ├── subperiod_robustness_summary.csv
│   │       ├── wasserstein_feature_robustness.csv
│   │       └── wasserstein_subperiod_stability.csv
│   ├── section_08_10/
│   │   ├── figures/
│   │   │   ├── 01_integrated_qlike_ranking.png
│   │   │   ├── 02_strategy_comparison.png
│   │   │   ├── 03_market_ranking_heatmap.png
│   │   │   ├── 04_benchmark_comparison.png
│   │   │   ├── 05_interactive_model_rankings.html
│   │   │   ├── 06_interactive_ranking_matrix.html
│   │   │   └── 07_wasserstein_contributions.html
│   │   ├── metadata/
│   │   │   ├── section_08_10_execution_metadata.json
│   │   │   └── section_08_10_sha256_checksums.csv
│   │   ├── models/
│   │   │   └── integrated_selection_configuration.json
│   │   └── tables/
│   │       ├── aggregate_benchmark_comparison.csv
│   │       ├── chapter_08_artifact_inventory.csv
│   │       ├── chapter_08_artifact_summary.csv
│   │       ├── computational_verification.csv
│   │       ├── integrated_aggregate_performance.csv
│   │       ├── integrated_aggregate_regime_performance.csv
│   │       ├── integrated_leave_one_market_out.csv
│   │       ├── integrated_loo_summary.csv
│   │       ├── integrated_market_forecast_performance.csv
│   │       ├── integrated_market_regime_performance.csv
│   │       ├── integrated_model_selection.csv
│   │       ├── integrated_ranking_stability.csv
│   │       ├── integrated_significance_summary.csv
│   │       ├── integrated_strategy_comparison.csv
│   │       ├── integrated_wasserstein_contributions.csv
│   │       ├── market_benchmark_comparison.csv
│   │       └── robustness_artifact_inventory.csv
│   ├── section_09_01/
│   │   ├── figures/
│   │   │   ├── empirical_loss_distributions.png
│   │   │   ├── interactive_market_risk_overview.html
│   │   │   └── market_annualized_volatility.png
│   │   ├── metadata/
│   │   │   ├── artifact_checksums.csv
│   │   │   └── section_09_01_metadata.json
│   │   ├── models/
│   │   │   └── financial_risk_configuration.json
│   │   └── tables/
│   │       ├── chronological_sample_boundaries.csv
│   │       ├── computational_verification.csv
│   │       ├── confidence_level_configuration.csv
│   │       ├── integrated_financial_risk_panel.csv
│   │       ├── integrated_volatility_risk_forecasts.csv
│   │       ├── market_risk_data_summary.csv
│   │       ├── regime_assignment_inventory.csv
│   │       ├── risk_horizon_availability.csv
│   │       ├── sample_observation_counts.csv
│   │       ├── tail_sample_diagnostics.csv
│   │       └── volatility_forecast_inventory.csv
│   ├── section_09_02/
│   │   ├── figures/
│   │   │   ├── historical_var_daily_99.png
│   │   │   ├── historical_var_exceedance_rates.png
│   │   │   ├── historical_var_quantile_loss.png
│   │   │   └── interactive_historical_var.html
│   │   ├── metadata/
│   │   │   ├── artifact_checksums.csv
│   │   │   └── section_09_02_metadata.json
│   │   ├── models/
│   │   │   └── historical_var_configuration.json
│   │   └── tables/
│   │       ├── aggregate_historical_var_performance.csv
│   │       ├── common_sample_var_performance.csv
│   │       ├── computational_verification.csv
│   │       ├── historical_var_calibration_summary.csv
│   │       ├── historical_var_forecasts.csv
│   │       ├── historical_var_performance.csv
│   │       ├── historical_var_tail_sample_diagnostics.csv
│   │       ├── primary_confidence_var_results.csv
│   │       └── rolling_window_diagnostics.csv
│   ├── section_09_03/
│   │   ├── figures/
│   │   │   ├── interactive_parametric_var.html
│   │   │   ├── parametric_var_daily_99.png
│   │   │   ├── parametric_var_exceedance_rates.png
│   │   │   ├── parametric_var_quantile_loss.png
│   │   │   └── student_t_degrees_of_freedom.png
│   │   ├── metadata/
│   │   │   ├── artifact_checksums.csv
│   │   │   └── section_09_03_metadata.json
│   │   ├── models/
│   │   │   └── parametric_var_configuration.json
│   │   └── tables/
│   │       ├── aggregate_model_rankings.csv
│   │       ├── aggregate_var_model_comparison.csv
│   │       ├── common_sample_var_performance.csv
│   │       ├── computational_verification.csv
│   │       ├── distributional_fit_summary.csv
│   │       ├── gaussian_student_t_fit_comparison.csv
│   │       ├── market_level_model_rankings.csv
│   │       ├── parametric_distribution_parameters.csv
│   │       ├── parametric_var_forecasts.csv
│   │       ├── parametric_var_performance.csv
│   │       └── primary_confidence_var_results.csv
│   ├── section_09_04/
│   │   ├── figures/
│   │   │   ├── figure_09_04_01_es_forecasts.png
│   │   │   ├── figure_09_04_02_var_es_comparison.png
│   │   │   ├── figure_09_04_03_es_heatmap.png
│   │   │   ├── interactive_es_confidence_sensitivity.html
│   │   │   └── interactive_es_forecasts.html
│   │   ├── metadata/
│   │   │   └── section_09_04_metadata.json
│   │   └── tables/
│   │       ├── aggregate_es_model_comparison.csv
│   │       ├── common_sample_es_diagnostics.csv
│   │       ├── es_model_diagnostics.csv
│   │       ├── historical_es_forecasts.csv
│   │       ├── integrated_var_es_forecasts.csv
│   │       └── parametric_es_forecasts.csv
│   ├── section_09_05/
│   │   ├── figures/
│   │   │   ├── conditional_es_comparison.png
│   │   │   └── interactive_conditional_es.html
│   │   ├── metadata/
│   │   │   └── section_09_05_metadata.json
│   │   └── tables/
│   │       ├── aggregate_conditional_risk_comparison.csv
│   │       ├── conditional_risk_diagnostics.csv
│   │       ├── conditional_var_es_forecasts.csv
│   │       └── student_t_calibration_parameters.csv
│   ├── section_09_06/
│   │   ├── figures/
│   │   │   ├── interactive_tail_wasserstein.html
│   │   │   ├── interactive_wasserstein_1.html
│   │   │   ├── wasserstein_1_comparison.png
│   │   │   └── wasserstein_2_comparison.png
│   │   ├── metadata/
│   │   │   └── section_09_06_metadata.json
│   │   └── tables/
│   │       ├── aggregate_tail_wasserstein.csv
│   │       ├── aggregate_wasserstein_comparison.csv
│   │       ├── best_models_w1.csv
│   │       ├── best_models_w2.csv
│   │       ├── gaussian_student_t_comparison.csv
│   │       ├── tail_wasserstein_distances.csv
│   │       └── wasserstein_distances.csv
│   ├── section_09_07/
│   │   ├── figures/
│   │   │   ├── market_risk_performance.png
│   │   │   ├── quantile_loss_model_comparison.png
│   │   │   └── regime_risk_amplification.png
│   │   ├── metadata/
│   │   │   └── section_09_07_metadata.json
│   │   └── tables/
│   │       ├── regime_conditioned_risk_forecasts.csv
│   │       ├── regime_specific_risk_summary.csv
│   │       ├── risk_amplification_summary.csv
│   │       ├── risk_model_comparison.csv
│   │       └── risk_model_performance_summary.csv
│   ├── section_09_08/
│   │   ├── figures/
│   │   │   ├── es_exceedance_sensitivity.png
│   │   │   ├── market_robust_es_comparison.png
│   │   │   ├── robust_es_sensitivity.png
│   │   │   └── robustness_premium_sensitivity.png
│   │   ├── metadata/
│   │   │   └── section_09_08_metadata.json
│   │   └── tables/
│   │       ├── ambiguity_sensitivity_summary.csv
│   │       ├── baseline_vs_robust_risk_comparison.csv
│   │       ├── distributionally_robust_risk_forecasts.csv
│   │       ├── robust_risk_market_summary.csv
│   │       └── robustness_premium_summary.csv
│   ├── section_09_09/
│   │   ├── figures/
│   │   │   ├── empirical_vs_evt_es.png
│   │   │   ├── empirical_vs_evt_quantile_loss.png
│   │   │   ├── evt_threshold_sensitivity.png
│   │   │   ├── gpd_shape_by_market.png
│   │   │   ├── mean_excess_function.png
│   │   │   └── var_coverage_error.png
│   │   ├── metadata/
│   │   │   └── section_09_09_metadata.json
│   │   └── tables/
│   │       ├── evt_risk_forecasts.csv
│   │       ├── evt_risk_performance_summary.csv
│   │       ├── evt_threshold_sensitivity.csv
│   │       ├── gpd_fit_failures.csv
│   │       ├── gpd_parameter_estimates.csv
│   │       ├── gpd_parameter_summary.csv
│   │       └── mean_excess_diagnostics.csv
│   ├── section_09_10/
│   │   ├── figures/
│   │   │   ├── figure_01_exceedance_rate_0.950.png
│   │   │   ├── figure_01_exceedance_rate_0.990.png
│   │   │   ├── figure_01_exceedance_rate_0.995.png
│   │   │   ├── figure_02_conditional_coverage_0.950.png
│   │   │   ├── figure_02_conditional_coverage_0.990.png
│   │   │   ├── figure_02_conditional_coverage_0.995.png
│   │   │   ├── figure_03_quantile_loss_0.950.png
│   │   │   ├── figure_03_quantile_loss_0.990.png
│   │   │   ├── figure_03_quantile_loss_0.995.png
│   │   │   ├── figure_04_joint_score_0.950.png
│   │   │   ├── figure_04_joint_score_0.990.png
│   │   │   └── figure_04_joint_score_0.995.png
│   │   └── tables/
│   │       ├── advanced_tail_risk_backtesting.csv
│   │       ├── consolidated_tail_risk_forecasts.csv
│   │       ├── coverage_and_independence_tests.csv
│   │       ├── exceedance_clustering_diagnostics.csv
│   │       ├── expected_shortfall_calibration.csv
│   │       ├── statistical_validation_summary.csv
│   │       └── tail_risk_model_rankings.csv
│   ├── section_09_11/
│   │   ├── figures/
│   │   │   ├── figure_01_average_rank_Joint_VaR_ES_0.950.png
│   │   │   ├── figure_01_average_rank_Joint_VaR_ES_0.990.png
│   │   │   ├── figure_01_average_rank_Joint_VaR_ES_0.995.png
│   │   │   ├── figure_01_average_rank_Quantile_Loss_0.950.png
│   │   │   ├── figure_01_average_rank_Quantile_Loss_0.990.png
│   │   │   ├── figure_01_average_rank_Quantile_Loss_0.995.png
│   │   │   ├── figure_02_MCS_membership_Joint_VaR_ES_0.950.png
│   │   │   ├── figure_02_MCS_membership_Joint_VaR_ES_0.990.png
│   │   │   ├── figure_02_MCS_membership_Joint_VaR_ES_0.995.png
│   │   │   ├── figure_02_MCS_membership_Quantile_Loss_0.950.png
│   │   │   ├── figure_02_MCS_membership_Quantile_Loss_0.990.png
│   │   │   ├── figure_02_MCS_membership_Quantile_Loss_0.995.png
│   │   │   ├── figure_03_DM_significance_Joint_VaR_ES_0.950.png
│   │   │   ├── figure_03_DM_significance_Joint_VaR_ES_0.990.png
│   │   │   ├── figure_03_DM_significance_Joint_VaR_ES_0.995.png
│   │   │   ├── figure_03_DM_significance_Quantile_Loss_0.950.png
│   │   │   ├── figure_03_DM_significance_Quantile_Loss_0.990.png
│   │   │   ├── figure_03_DM_significance_Quantile_Loss_0.995.png
│   │   │   ├── figure_04_bootstrap_significance_Joint_VaR_ES_0.950.png
│   │   │   ├── figure_04_bootstrap_significance_Joint_VaR_ES_0.990.png
│   │   │   ├── figure_04_bootstrap_significance_Joint_VaR_ES_0.995.png
│   │   │   ├── figure_04_bootstrap_significance_Quantile_Loss_0.950.png
│   │   │   ├── figure_04_bootstrap_significance_Quantile_Loss_0.990.png
│   │   │   └── figure_04_bootstrap_significance_Quantile_Loss_0.995.png
│   │   └── tables/
│   │       ├── aggregate_model_performance.csv
│   │       ├── common_sample_summary.csv
│   │       ├── MCS_elimination_history.csv
│   │       ├── model_confidence_set.csv
│   │       ├── pairwise_DM_bootstrap_tests.csv
│   │       ├── predictive_accuracy_rankings.csv
│   │       └── statistical_significance_summary.csv
│   ├── section_09_12/
│   │   ├── figures/
│   │   │   ├── Figure_9_12_10_Correlation_vs_Tail_Dependence.png
│   │   │   ├── Figure_9_12_1_Upper_Tail_Dependence.png
│   │   │   ├── Figure_9_12_2_Lower_Tail_Dependence.png
│   │   │   ├── Figure_9_12_3_Tail_Dependence_Asymmetry.png
│   │   │   ├── Figure_9_12_4_Joint_Extreme_Loss.png
│   │   │   ├── Figure_9_12_5_Exceedance_Amplification.png
│   │   │   ├── Figure_9_12_6_Threshold_Sensitivity.png
│   │   │   ├── Figure_9_12_7_Systemic_Risk_Rankings.png
│   │   │   └── Figure_9_12_8_Tail_Dependence_Network.png
│   │   └── tables/
│   │       ├── aligned_cross_market_losses.csv
│   │       ├── correlation_vs_tail_dependence.csv
│   │       ├── cross_market_tail_dependence_all_thresholds.csv
│   │       ├── empirical_copula_pseudo_observations.csv
│   │       ├── joint_exceedance_amplification_matrix.csv
│   │       ├── joint_extreme_loss_pair_rankings.csv
│   │       ├── joint_lower_probability_matrix.csv
│   │       ├── joint_upper_probability_matrix.csv
│   │       ├── lower_tail_dependence_matrix.csv
│   │       ├── primary_tail_dependence_results.csv
│   │       ├── systemic_tail_dependence_rankings.csv
│   │       ├── tail_asymmetry_matrix.csv
│   │       ├── tail_dependence_network_edges.csv
│   │       ├── tail_threshold_sensitivity.csv
│   │       └── upper_tail_dependence_matrix.csv
│   ├── section_09_13/
│   │   ├── figures/
│   │   │   ├── Figure_9_13_10_Connectedness_Distribution.png
│   │   │   ├── Figure_9_13_1_Conditional_Volatility.png
│   │   │   ├── Figure_9_13_2_Dynamic_Systemic_Connectedness.png
│   │   │   ├── Figure_9_13_3_Dynamic_Pairwise_Correlations.png
│   │   │   ├── Figure_9_13_4_Average_DCC_Correlation_Matrix.png
│   │   │   ├── Figure_9_13_5_Latest_DCC_Correlation_Matrix.png
│   │   │   ├── Figure_9_13_6_Market_Connectedness_Rankings.png
│   │   │   ├── Figure_9_13_7_Correlation_Stress_Indicator.png
│   │   │   └── Figure_9_13_8_Static_vs_Dynamic_Correlation.png
│   │   ├── models/
│   │   │   └── dcc_dynamic_matrices.npz
│   │   └── tables/
│   │       ├── aligned_cross_market_returns.csv
│   │       ├── average_dynamic_correlation_matrix.csv
│   │       ├── average_dynamic_covariance_matrix.csv
│   │       ├── conditional_garch_volatility.csv
│   │       ├── dcc_garch_parameter_estimates.csv
│   │       ├── dcc_numerical_validation.csv
│   │       ├── dynamic_connectedness_market_rankings.csv
│   │       ├── dynamic_pairwise_correlation_summary.csv
│   │       ├── dynamic_pairwise_correlations.csv
│   │       ├── dynamic_pairwise_covariances.csv
│   │       ├── dynamic_systemic_connectedness.csv
│   │       ├── high_correlation_stress_events.csv
│   │       ├── latest_conditional_correlation_matrix.csv
│   │       ├── latest_conditional_covariance_matrix.csv
│   │       ├── market_dynamic_connectedness.csv
│   │       ├── standardised_garch_innovations.csv
│   │       ├── static_vs_dynamic_correlation.csv
│   │       ├── unconditional_innovation_covariance.csv
│   │       └── univariate_garch_parameters.csv
│   ├── section_09_14/
│   │   ├── figures/
│   │   │   ├── figure_01_copula_model_aic.png
│   │   │   ├── figure_02_upper_tail_dependence.png
│   │   │   ├── figure_03_lower_tail_dependence.png
│   │   │   ├── figure_04_student_t_tail_dependence.png
│   │   │   ├── figure_05_tail_dependence_curves.png
│   │   │   ├── figure_06_portfolio_var_99.png
│   │   │   ├── figure_07_portfolio_es_99.png
│   │   │   ├── figure_08_simulated_loss_distributions.png
│   │   │   └── figure_09_dcc_vs_copula.png
│   │   ├── models/
│   │   │   ├── copula_dependence_matrices.npz
│   │   │   └── copula_model_parameters.json
│   │   └── tables/
│   │       ├── aligned_multivariate_losses.csv
│   │       ├── copula_model_comparison.csv
│   │       ├── copula_portfolio_var_es.csv
│   │       ├── copula_pseudo_observations.csv
│   │       ├── copula_vs_dcc_comparison.csv
│   │       ├── empirical_lower_tail_matrix.csv
│   │       ├── empirical_tail_dependence.csv
│   │       ├── empirical_tail_summary.csv
│   │       ├── empirical_upper_tail_matrix.csv
│   │       ├── gaussian_copula_correlation.csv
│   │       ├── numerical_validation.csv
│   │       ├── student_t_tail_dependence_matrix.csv
│   │       └── theoretical_tail_dependence.csv
│   ├── section_09_15/
│   │   ├── figures/
│   │   │   ├── figure_01_oos_var_forecasts.png
│   │   │   ├── figure_02_oos_es_forecasts.png
│   │   │   ├── figure_03_exception_rates.png
│   │   │   ├── figure_04_quantile_loss.png
│   │   │   ├── figure_05_joint_var_es_score.png
│   │   │   ├── figure_06_rolling_student_t_df.png
│   │   │   ├── figure_07_cumulative_exceptions.png
│   │   │   └── figure_08_conditional_coverage.png
│   │   ├── models/
│   │   │   └── copula_oos_configuration.json
│   │   └── tables/
│   │       ├── copula_coverage_backtests.csv
│   │       ├── copula_forecast_performance.csv
│   │       ├── copula_oos_model_ranking.csv
│   │       ├── copula_oos_risk_forecasts.csv
│   │       ├── copula_oos_scored_forecasts.csv
│   │       ├── diebold_mariano_comparisons.csv
│   │       ├── numerical_validation.csv
│   │       └── rolling_copula_parameters.csv
│   ├── section_09_16/
│   │   ├── figures/
│   │   │   ├── figure_01_conditional_var.png
│   │   │   ├── figure_02_conditional_es.png
│   │   │   ├── figure_03_garch_persistence.png
│   │   │   ├── figure_04_quantile_loss.png
│   │   │   ├── figure_05_exception_rates.png
│   │   │   ├── figure_06_conditional_coverage.png
│   │   │   ├── figure_07_student_t_df.png
│   │   │   ├── figure_08_joint_var_es_score.png
│   │   │   └── figure_09_cumulative_exceptions.png
│   │   ├── models/
│   │   │   └── conditional_copula_garch_configuration.json
│   │   └── tables/
│   │       ├── conditional_copula_coverage_tests.csv
│   │       ├── conditional_copula_dm_tests.csv
│   │       ├── conditional_copula_model_ranking.csv
│   │       ├── conditional_copula_oos_forecasts.csv
│   │       ├── conditional_copula_performance.csv
│   │       ├── conditional_copula_scored_forecasts.csv
│   │       ├── garch_persistence_summary.csv
│   │       ├── numerical_validation.csv
│   │       ├── rolling_copula_parameters.csv
│   │       └── rolling_garch_parameters.csv
│   ├── section_09_17/
│   │   ├── figures/
│   │   │   ├── figure_01_var_forecasts.png
│   │   │   ├── figure_02_es_forecasts.png
│   │   │   ├── figure_03_gpd_shape_stability.png
│   │   │   ├── figure_04_mean_excess.png
│   │   │   ├── figure_05_tail_dependence_heatmap.png
│   │   │   ├── figure_06_quantile_loss.png
│   │   │   └── figure_07_systemic_probability.png
│   │   ├── models/
│   │   │   └── evt_copula_configuration.json
│   │   └── tables/
│   │       ├── copula_tail_dependence.csv
│   │       ├── evt_copula_coverage_tests.csv
│   │       ├── evt_copula_dm_tests.csv
│   │       ├── evt_copula_model_ranking.csv
│   │       ├── evt_copula_oos_forecasts.csv
│   │       ├── evt_copula_performance.csv
│   │       ├── evt_copula_scored_forecasts.csv
│   │       ├── evt_garch_parameters.csv
│   │       ├── gpd_threshold_diagnostics.csv
│   │       ├── numerical_validation.csv
│   │       ├── systemic_risk_forecasts.csv
│   │       └── systemic_risk_summary.csv
│   ├── section_09_18/
│   │   ├── figures/
│   │   │   ├── figure_01_dynamic_correlation.png
│   │   │   ├── figure_02_dynamic_tail_dependence.png
│   │   │   ├── figure_03_portfolio_var.png
│   │   │   ├── figure_04_expected_shortfall.png
│   │   │   ├── figure_05_systemic_probability.png
│   │   │   ├── figure_06_tail_dependence_heatmap.png
│   │   │   ├── figure_07_quantile_loss.png
│   │   │   ├── figure_08_dynamic_parameters.png
│   │   │   ├── figure_09_systemic_brier_score.png
│   │   │   └── figure_10_stress_dependence.png
│   │   ├── models/
│   │   │   └── dynamic_copula_configuration.json
│   │   └── tables/
│   │       ├── dynamic_copula_coverage_tests.csv
│   │       ├── dynamic_copula_dm_tests.csv
│   │       ├── dynamic_copula_oos_forecasts.csv
│   │       ├── dynamic_copula_parameters.csv
│   │       ├── dynamic_copula_performance.csv
│   │       ├── dynamic_copula_scored_forecasts.csv
│   │       ├── dynamic_dependence_daily.csv
│   │       ├── dynamic_dependence_summary.csv
│   │       ├── dynamic_model_ranking.csv
│   │       ├── dynamic_pairwise_dependence.csv
│   │       ├── dynamic_parameter_summary.csv
│   │       ├── dynamic_stress_analysis.csv
│   │       ├── dynamic_stress_summary.csv
│   │       ├── dynamic_systemic_forecasts.csv
│   │       ├── dynamic_systemic_summary.csv
│   │       ├── garch_marginal_parameters.csv
│   │       └── numerical_validation.csv
│   ├── section_09_19/
│   │   ├── figures/
│   │   │   ├── figure_01_aic_selection.png
│   │   │   ├── figure_02_tail_dependence.png
│   │   │   ├── figure_03_tail_asymmetry.png
│   │   │   ├── figure_04_upper_tail_heatmap.png
│   │   │   ├── figure_05_contagion_heatmap.png
│   │   │   ├── figure_06_brier_scores.png
│   │   │   ├── figure_07_log_scores.png
│   │   │   ├── figure_08_market_connectedness.png
│   │   │   ├── figure_09_empirical_joint_tails.png
│   │   │   └── figure_10_model_ranking.png
│   │   ├── models/
│   │   │   └── asymmetric_copula_configuration.json
│   │   └── tables/
│   │       ├── asymmetric_copula_aic_selection.csv
│   │       ├── asymmetric_copula_asymmetric_selection.csv
│   │       ├── asymmetric_copula_bic_selection.csv
│   │       ├── asymmetric_copula_contagion.csv
│   │       ├── asymmetric_copula_daily_scores.csv
│   │       ├── asymmetric_copula_dependence_daily.csv
│   │       ├── asymmetric_copula_dependence_summary.csv
│   │       ├── asymmetric_copula_dm_tests.csv
│   │       ├── asymmetric_copula_empirical_tails.csv
│   │       ├── asymmetric_copula_garch_parameters.csv
│   │       ├── asymmetric_copula_model_ranking.csv
│   │       ├── asymmetric_copula_network_degree.csv
│   │       ├── asymmetric_copula_network_edges.csv
│   │       ├── asymmetric_copula_oos_forecasts.csv
│   │       ├── asymmetric_copula_pairwise_summary.csv
│   │       ├── asymmetric_copula_parameters.csv
│   │       ├── asymmetric_copula_performance.csv
│   │       ├── asymmetric_copula_scored_forecasts.csv
│   │       ├── asymmetric_copula_stress_summary.csv
│   │       └── numerical_validation.csv
│   ├── section_09_20/
│   │   ├── figures/
│   │   │   ├── 01_copula_log_scores.png
│   │   │   ├── 02_portfolio_var.png
│   │   │   ├── 03_expected_shortfall.png
│   │   │   ├── 04_systemic_distress.png
│   │   │   ├── 05_final_systemic_risk.png
│   │   │   ├── 06_joint_distress_distribution.png
│   │   │   ├── 07_final_var_comparison.png
│   │   │   ├── 08_final_es_comparison.png
│   │   │   ├── 09_student_t_degrees_of_freedom.png
│   │   │   └── 10_estimation_runtime.png
│   │   ├── models/
│   │   │   ├── elliptical_parameters.npz
│   │   │   ├── R_Vine_Full.json
│   │   │   ├── R_Vine_Truncated.json
│   │   │   └── section_09_20_configuration.json
│   │   └── tables/
│   │       ├── aligned_loss_panel.csv
│   │       ├── final_systemic_risk.csv
│   │       ├── joint_distress_distribution.csv
│   │       ├── kendall_tau_matrix.csv
│   │       ├── kupiec_backtesting.csv
│   │       ├── model_comparison.csv
│   │       ├── rolling_fit_runtime.csv
│   │       ├── rolling_oos_forecasts.csv
│   │       ├── rolling_parameter_estimates.csv
│   │       ├── rolling_runtime.csv
│   │       ├── spearman_matrix.csv
│   │       └── vine_model_summary.csv
│   ├── section_09_21/
│   │   ├── figures/
│   │   │   ├── 01_dynamic_average_correlation.png
│   │   │   ├── 02_systemic_concentration.png
│   │   │   ├── 03_dynamic_var_forecasts.png
│   │   │   ├── 04_dynamic_expected_shortfall.png
│   │   │   ├── 05_dynamic_systemic_distress.png
│   │   │   ├── 06_predictive_log_score.png
│   │   │   ├── 07_final_dynamic_correlation_matrix.png
│   │   │   ├── 08_dynamic_persistence.png
│   │   │   ├── 09_joint_distress_distribution.png
│   │   │   ├── 10_conditional_systemic_risk.png
│   │   │   ├── delta_covar_distribution.png
│   │   │   ├── delta_covar_heatmap_95.png
│   │   │   ├── delta_covar_heatmap_99.png
│   │   │   ├── dynamic_connectedness_95.png
│   │   │   ├── dynamic_connectedness_99.png
│   │   │   ├── market_systemic_strength_95.png
│   │   │   ├── market_systemic_strength_99.png
│   │   │   ├── systemic_risk_concentration_95.png
│   │   │   ├── systemic_risk_concentration_99.png
│   │   │   ├── systemic_risk_network_95.png
│   │   │   └── systemic_risk_network_99.png
│   │   ├── models/
│   │   │   ├── dynamic_copula_parameters.npz
│   │   │   ├── quantile_regression_parameters.csv
│   │   │   └── section_09_21_configuration.json
│   │   └── tables/
│   │       ├── aligned_loss_panel.csv
│   │       ├── conditional_quantile_backtesting.csv
│   │       ├── conditional_systemic_risk.csv
│   │       ├── dynamic_dependence_summary.csv
│   │       ├── dynamic_network_connectedness.csv
│   │       ├── dynamic_pairwise_correlations.csv
│   │       ├── dynamic_systemic_risk_network_edges.csv
│   │       ├── final_dynamic_correlation_matrix.csv
│   │       ├── final_portfolio_systemic_risk.csv
│   │       ├── joint_distress_distribution.csv
│   │       ├── kupiec_backtesting.csv
│   │       ├── model_comparison.csv
│   │       ├── rolling_directional_covar_delta_covar.csv
│   │       ├── rolling_individual_market_var.csv
│   │       ├── rolling_oos_forecasts.csv
│   │       ├── rolling_parameter_estimates.csv
│   │       ├── rolling_runtime.csv
│   │       ├── systemic_risk_concentration_summary.csv
│   │       ├── systemic_risk_market_centrality.csv
│   │       └── systemic_transmitter_receiver_rankings.csv
│   ├── section_09_22/
│   │   ├── figures/
│   │   │   ├── covaR_mes_comparison_95.png
│   │   │   ├── covaR_mes_comparison_99.png
│   │   │   ├── delta_covar_systemic_heatmap_95.png
│   │   │   ├── delta_covar_systemic_heatmap_99.png
│   │   │   ├── dynamic_delta_covar_95.png
│   │   │   ├── dynamic_delta_covar_99.png
│   │   │   ├── dynamic_mes_loo_95.png
│   │   │   ├── dynamic_mes_loo_99.png
│   │   │   ├── quantile_loss_comparison_95.png
│   │   │   ├── quantile_loss_comparison_99.png
│   │   │   ├── systemic_concentration_95.png
│   │   │   ├── systemic_concentration_99.png
│   │   │   ├── systemic_risk_rankings_95.png
│   │   │   ├── systemic_risk_rankings_99.png
│   │   │   ├── weighted_es_contribution_95.png
│   │   │   └── weighted_es_contribution_99.png
│   │   ├── models/
│   │   │   ├── section_09_22_configuration.json
│   │   │   └── systemic_covar_parameters.csv
│   │   └── tables/
│   │       ├── concentration_summary.csv
│   │       ├── conditional_quantile_backtesting.csv
│   │       ├── covaR_mes_rank_correlation.csv
│   │       ├── dynamic_systemic_risk_rankings.csv
│   │       ├── expected_shortfall_decomposition.csv
│   │       ├── mes_tail_event_validation.csv
│   │       ├── rolling_systemic_risk_estimates.csv
│   │       ├── systemic_risk_concentration.csv
│   │       ├── systemic_risk_rankings.csv
│   │       └── systemic_risk_summary_statistics.csv
│   ├── section_09_23/
│   │   ├── figures/
│   │   │   ├── figure_01_tail_dependence.png
│   │   │   ├── figure_02_contagion_adjacency.png
│   │   │   ├── figure_03_systemic_importance.png
│   │   │   ├── figure_04_net_transmission.png
│   │   │   ├── figure_05_directed_contagion_network.png
│   │   │   ├── figure_06_dynamic_interconnectedness.png
│   │   │   ├── figure_07_dynamic_network_density.png
│   │   │   ├── figure_08_shock_propagation.png
│   │   │   ├── figure_09_oos_brier_skill.png
│   │   │   ├── figure_10_dynamic_systemic_importance.png
│   │   │   └── figure_11_threshold_sensitivity.png
│   │   ├── models/
│   │   │   ├── initial_contagion_network.npz
│   │   │   └── section_09_23_configuration.json
│   │   └── tables/
│   │       ├── conditional_contagion_probability.csv
│   │       ├── directed_contagion_adjacency.csv
│   │       ├── directed_contagion_edges.csv
│   │       ├── empirical_tail_dependence.csv
│   │       ├── excess_contagion_probability.csv
│   │       ├── extreme_event_frequency.csv
│   │       ├── infinite_horizon_propagation.csv
│   │       ├── initial_network_statistics.csv
│   │       ├── lagged_joint_extreme_counts.csv
│   │       ├── network_propagation_stress_test.csv
│   │       ├── network_threshold_sensitivity.csv
│   │       ├── oos_brier_skill_scores.csv
│   │       ├── oos_contagion_probability_forecasts.csv
│   │       ├── oos_forecast_evaluation.csv
│   │       ├── rolling_network_statistics.csv
│   │       ├── rolling_systemic_importance.csv
│   │       ├── shrunken_contagion_probability.csv
│   │       └── systemic_importance_ranking.csv
│   ├── section_09_24/
│   │   ├── figures/
│   │   │   ├── figure_01_systemic_distress_frequency.png
│   │   │   ├── figure_02_oos_probability_forecasts.png
│   │   │   ├── figure_03_brier_score_comparison.png
│   │   │   ├── figure_04_brier_skill_score.png
│   │   │   ├── figure_05_roc_curves.png
│   │   │   ├── figure_06_precision_recall_curves.png
│   │   │   ├── figure_07_probability_calibration.png
│   │   │   ├── figure_08_logistic_coefficients.png
│   │   │   ├── figure_09_random_forest_importance.png
│   │   │   ├── figure_10_gradient_boosting_importance.png
│   │   │   ├── figure_11_permutation_importance.png
│   │   │   ├── figure_12_time_series_cross_validation.png
│   │   │   ├── figure_13_network_risk_features.png
│   │   │   └── figure_14_selected_model_forecast.png
│   │   ├── models/
│   │   │   ├── gradient_boosting.joblib
│   │   │   ├── logistic_regression.joblib
│   │   │   ├── random_forest.joblib
│   │   │   ├── section_09_24_configuration.json
│   │   │   ├── section_09_24_performance_summary.json
│   │   │   ├── selected_systemic_risk_model.joblib
│   │   │   └── systemic_risk_feature_schema.joblib
│   │   └── tables/
│   │       ├── confusion_matrix_results.csv
│   │       ├── extreme_loss_thresholds.csv
│   │       ├── feature_group_importance.csv
│   │       ├── feature_inventory.csv
│   │       ├── gradient_boosting_feature_importance.csv
│   │       ├── logistic_regression_coefficients.csv
│   │       ├── oos_model_comparison.csv
│   │       ├── oos_systemic_risk_forecasts.csv
│   │       ├── permutation_feature_importance.csv
│   │       ├── probability_calibration.csv
│   │       ├── random_forest_feature_importance.csv
│   │       ├── systemic_risk_ml_dataset.csv
│   │       ├── time_series_cv_results.csv
│   │       └── time_series_cv_summary.csv
│   ├── section_09_25/
│   │   ├── figures/
│   │   │   ├── global_market_empirical_tail_risk.png
│   │   │   ├── global_market_risk_volatility.png
│   │   │   ├── integrated_systemic_risk_brier_comparison.png
│   │   │   └── integrated_systemic_risk_brier_skill.png
│   │   ├── models/
│   │   │   ├── integrated_risk_research_summary.json
│   │   │   └── section_09_25_configuration.json
│   │   └── tables/
│   │       ├── chapter_09_artifact_inventory.csv
│   │       ├── forecast_schema_diagnostics.json
│   │       ├── integrated_forecast_model_comparison.csv
│   │       ├── integrated_forecasts_long_format.csv
│   │       ├── integrated_market_risk_summary.csv
│   │       ├── integrated_pipeline_coverage.csv
│   │       ├── section_09_24_original_comparison.csv
│   │       └── section_09_24_saved_model_comparison.csv
│   ├── section_10_01/
│   │   ├── figures/
│   │   │   └── project_integration_dashboard.png
│   │   ├── models/
│   │   ├── tables/
│   │   │   ├── project_artifact_category_summary.csv
│   │   │   ├── project_artifact_manifest.csv
│   │   │   ├── project_dataset_quality.csv
│   │   │   ├── project_integration_anchors.csv
│   │   │   ├── project_integration_components.csv
│   │   │   ├── project_notebook_validation.csv
│   │   │   ├── project_tabular_schema.csv
│   │   │   └── project_validation_checks.csv
│   │   └── project_integration_summary.json
│   ├── section_10_02/
│   │   ├── figures/
│   │   │   ├── cross_market_loss_distribution.png
│   │   │   └── probability_forecast_brier_comparison.png
│   │   ├── models/
│   │   └── tables/
│   │       ├── financial_time_series_diagnostics.csv
│   │       ├── mathematical_statistical_validation_checks.csv
│   │       ├── mathematical_statistical_validation_summary.json
│   │       ├── numerical_integrity_report.csv
│   │       ├── probability_forecast_validation.csv
│   │       └── risk_measure_coherence_report.csv
│   ├── section_10_03/
│   │   ├── figures/
│   │   │   ├── empirical_brier_score_comparison.png
│   │   │   ├── empirical_cross_market_loss_distributions.png
│   │   │   ├── empirical_market_var_expected_shortfall.png
│   │   │   ├── empirical_precision_recall_comparison.png
│   │   │   ├── empirical_probability_calibration.png
│   │   │   └── empirical_roc_curve_comparison.png
│   │   ├── models/
│   │   └── tables/
│   │       ├── comprehensive_empirical_performance_summary.json
│   │       ├── empirical_brier_bootstrap_comparison.csv
│   │       ├── empirical_classification_performance.csv
│   │       ├── empirical_cross_market_summary.csv
│   │       ├── empirical_forecast_performance_metrics.csv
│   │       ├── empirical_market_loss_statistics.csv
│   │       ├── empirical_model_ranking.csv
│   │       ├── empirical_performance_validation_checks.csv
│   │       ├── empirical_precision_recall_curve_coordinates.csv
│   │       ├── empirical_probability_calibration.csv
│   │       ├── empirical_roc_curve_coordinates.csv
│   │       └── section_10_03_output_manifest.csv
│   ├── section_10_04/
│   │   ├── figures/
│   │   │   ├── cross_model_brier_score_comparison.png
│   │   │   ├── cross_model_log_loss_comparison.png
│   │   │   ├── cross_model_precision_recall_comparison.png
│   │   │   ├── cross_model_ranking_comparison.png
│   │   │   ├── cross_model_relative_skill_comparison.png
│   │   │   └── cross_model_roc_comparison.png
│   │   ├── models/
│   │   └── tables/
│   │       ├── cross_model_benchmark_performance.csv
│   │       ├── cross_model_benchmark_validation_checks.csv
│   │       ├── cross_model_benchmarking_summary.json
│   │       ├── cross_model_bootstrap_intervals.csv
│   │       ├── cross_model_metric_rankings.csv
│   │       ├── cross_model_pairwise_loss_comparisons.csv
│   │       ├── cross_model_relative_skill_scores.csv
│   │       └── cross_model_statistical_tests.csv
│   ├── section_10_05/
│   │   ├── figures/
│   │   │   ├── classification_threshold_sensitivity.png
│   │   │   ├── cross_market_robustness_comparison.png
│   │   │   ├── model_ranking_sensitivity.png
│   │   │   ├── ordinary_vs_block_bootstrap.png
│   │   │   └── temporal_subsample_brier_comparison.png
│   │   ├── models/
│   │   └── tables/
│   │       ├── block_bootstrap_intervals.csv
│   │       ├── cross_market_robustness_statistics.csv
│   │       ├── model_ranking_sensitivity.csv
│   │       ├── ordinary_bootstrap_intervals.csv
│   │       ├── robustness_sensitivity_summary.json
│   │       ├── robustness_validation_checks.csv
│   │       ├── temporal_subsample_performance.csv
│   │       └── threshold_sensitivity_performance.csv
│   ├── section_10_06/
│   │   ├── figures/
│   │   │   ├── dataset_scalability.png
│   │   │   ├── execution_time_benchmark.png
│   │   │   └── memory_scalability.png
│   │   ├── models/
│   │   │   └── benchmark_configuration.json
│   │   └── tables/
│   │       ├── computational_benchmark_results.csv
│   │       ├── computational_efficiency_summary.json
│   │       ├── computational_environment.csv
│   │       ├── computational_validation_checks.csv
│   │       ├── dataset_scalability_results.csv
│   │       └── forecast_evaluation_efficiency.csv
│   ├── section_10_07/
│   │   ├── figures/
│   │   ├── models/
│   │   │   └── reproducibility_configuration.json
│   │   └── tables/
│   │       ├── environment_reproducibility_manifest.csv
│   │       ├── input_integrity_manifest.csv
│   │       ├── project_artifact_integrity_manifest.csv
│   │       ├── reproducibility_consistency_results.csv
│   │       ├── reproducibility_summary.json
│   │       └── reproducibility_validation_checks.csv
│   ├── section_10_08/
│   │   ├── figures/
│   │   │   ├── integrated_chapter10_validation_coverage.png
│   │   │   ├── integrated_cross_market_excess_kurtosis.png
│   │   │   ├── integrated_cross_market_loss_volatility.png
│   │   │   └── integrated_forecast_brier_scores.png
│   │   ├── models/
│   │   │   ├── forecast_sample_metadata.json
│   │   │   ├── integrated_execution_summary.json
│   │   │   └── integrated_project_findings.json
│   │   └── tables/
│   │       ├── integrated_chapter10_validation_status.csv
│   │       ├── integrated_computational_evidence.csv
│   │       ├── integrated_cross_market_profile.csv
│   │       ├── integrated_findings_register.csv
│   │       ├── integrated_forecast_performance.csv
│   │       ├── integrated_reproducibility_evidence.csv
│   │       ├── integrated_results_evidence_register.csv
│   │       ├── integrated_robustness_evidence.csv
│   │       └── integrated_validation_checks.csv
│   ├── section_10_09/
│   │   ├── figures/
│   │   ├── models/
│   │   └── tables/
│   └── tables/
│       ├── column_missing_values.csv
│       ├── date_integrity_report.csv
│       ├── market_quality_summary.csv
│       ├── mfdl03_consolidated_market_statistics.csv
│       ├── mfdl03_cross_market_calendar_coverage.csv
│       ├── mfdl03_data_cleaning_summary.csv
│       ├── mfdl03_data_dictionary.csv
│       ├── mfdl03_data_file_inventory.csv
│       ├── mfdl03_data_source_register.csv
│       ├── mfdl03_extreme_return_observations.csv
│       ├── mfdl03_extreme_return_summary.csv
│       ├── mfdl03_final_output_inventory.csv
│       ├── mfdl03_final_readiness_assessment.csv
│       ├── mfdl03_historical_data_collection_report.csv
│       ├── mfdl03_missing_value_diagnostics.csv
│       ├── mfdl03_numeric_integrity_diagnostics.csv
│       ├── mfdl03_price_series_summary.csv
│       ├── mfdl03_price_variable_selection_report.csv
│       ├── mfdl03_return_calculation_summary.csv
│       ├── mfdl03_return_descriptive_statistics.csv
│       ├── mfdl03_transformation_history.csv
│       ├── mfdl03_union_panel_missingness.csv
│       ├── mfdl04_comprehensive_descriptive_statistics.csv
│       ├── mfdl04_cross_market_statistical_summary.csv
│       ├── mfdl04_empirical_distribution_summary.csv
│       ├── mfdl04_empirical_distribution_validation.csv
│       ├── mfdl04_empirical_quantile_comparison.csv
│       ├── mfdl04_market_level_data_summary.csv
│       ├── mfdl04_robust_distributional_comparison.csv
│       ├── mfdl04_section45_cross_market_risk_rankings.csv
│       ├── mfdl04_section45_historical_gaussian_var_es.csv
│       ├── mfdl04_section45_output_inventory.csv
│       ├── mfdl04_section45_tail_exceedance_diagnostics.csv
│       ├── mfdl04_section46_closest_and_most_distant_pairs.csv
│       ├── mfdl04_section46_empirical_quantile_profiles.csv
│       ├── mfdl04_section46_market_similarity_summary.csv
│       ├── mfdl04_section46_output_inventory.csv
│       ├── mfdl04_section46_pairwise_distributional_distances.csv
│       ├── mfdl04_section46_raw_energy_distance_matrix.csv
│       ├── mfdl04_section46_raw_ks_statistic_matrix.csv
│       ├── mfdl04_section46_raw_wasserstein_1_matrix.csv
│       ├── mfdl04_section46_raw_wasserstein_2_approx_matrix.csv
│       ├── mfdl04_section46_standardised_distributional_distances.csv
│       ├── mfdl04_section46_standardised_energy_distance_matrix.csv
│       ├── mfdl04_section46_standardised_ks_statistic_matrix.csv
│       ├── mfdl04_section46_standardised_wasserstein_1_matrix.csv
│       ├── mfdl04_section46_standardised_wasserstein_2_approx_matrix.csv
│       ├── mfdl04_section47_cross_market_temporal_summary.csv
│       ├── mfdl04_section47_distributional_evolution_summary.csv
│       ├── mfdl04_section47_output_inventory.csv
│       ├── mfdl04_section47_rolling_distribution_statistics.csv
│       ├── mfdl04_section47_rolling_distributional_statistics.csv
│       ├── mfdl04_section47_wasserstein_distributional_drift.csv
│       ├── mfdl04_section48_common_date_observation_counts.csv
│       ├── mfdl04_section48_lower_tail_coexceedance.csv
│       ├── mfdl04_section48_output_inventory.csv
│       ├── mfdl04_section48_pearson_correlation.csv
│       ├── mfdl04_section48_spearman_correlation.csv
│       ├── mfdl04_section49_clustering_readiness.csv
│       ├── mfdl04_section49_distributional_readiness_statistics.csv
│       ├── mfdl04_section49_distributional_similarity_ranking.csv
│       ├── mfdl04_section49_output_inventory.csv
│       ├── mfdl04_section49_wasserstein_distance_matrix.csv
│       ├── mfdl04_section_44_cross_market_summary.csv
│       ├── mfdl04_section_44_distributional_statistics.csv
│       ├── mfdl04_section_44_extreme_observations.csv
│       ├── mfdl04_section_44_gaussian_benchmark.csv
│       ├── mfdl04_section_44_output_inventory.csv
│       ├── mfdl04_section_44_plotly_inventory.csv
│       ├── mfdl04_section_44_quantile_comparison.csv
│       ├── mfdl04_section_44_standardized_returns.csv
│       ├── mfdl04_section_44_tail_probability_comparison.csv
│       ├── mfdl05_section52_inventory.csv
│       ├── mfdl05_section52_wasserstein_1.csv
│       ├── mfdl05_section52_wasserstein_2.csv
│       ├── mfdl05_section53_barycenter_quantiles.csv
│       ├── mfdl05_section53_inventory.csv
│       ├── mfdl05_section53_market_barycenter.csv
│       ├── mfdl05_section53_summary.csv
│       ├── mfdl05_section54_assignments.csv
│       ├── mfdl05_section54_cluster_barycenters.csv
│       ├── mfdl05_section54_inventory.csv
│       ├── mfdl05_section54_k_evaluation.csv
│       ├── mfdl05_section55_cluster_stability.csv
│       ├── mfdl05_section55_gap_statistic.csv
│       ├── mfdl05_section55_inventory.csv
│       ├── mfdl05_section55_market_silhouettes.csv
│       ├── mfdl05_section55_model_evaluation.csv
│       ├── mfdl05_section55_selected_assignments.csv
│       ├── mfdl05_section55_stability_replications.csv
│       ├── mfdl05_section56_barycenters.csv
│       ├── mfdl05_section56_cluster_profiles.csv
│       ├── mfdl05_section56_distance_matrix.csv
│       ├── mfdl05_section56_inventory.csv
│       ├── mfdl05_section56_market_distances.csv
│       ├── mfdl05_section56_market_profiles.csv
│       ├── mfdl05_section56_risk_comparison.csv
│       └── ohlc_consistency_report.csv
├── references/
├── src/
│   ├── clustering/
│   ├── distributions/
│   └── optimal_transport/
├── tests/
│   ├── integration/
│   ├── unit/
│   └── validation/
├── Copy of MFDL_00_Project_Foundation.ipynb
├── MFDL_00_Project_Foundation.ipynb
├── MFDL_01_Research_Foundation.ipynb
└── MFDL_02_Project_Design.ipynb
```

## Main repository components

| Component | Purpose |
|---|---|
| `data/` | Project datasets and related data files, where present |
| `notebooks/` | Interactive notebooks and computational workflows, where present |
| `src/` | Reusable project source code, where present |
| `outputs/` | Generated tables, figures, models and other project outputs |
| `references/` | Supporting references and technical materials, where present |
| `docs/` | Project documentation and generated catalogues |

The presence of each component is determined by the repository inventory.
The table describes the intended organizational role and does not imply
that every directory currently contains files.

## Project execution conventions

1. Use the existing project root and established notebook structure.
2. Preserve previously completed project sections and their outputs.
3. Keep input data distinct from generated outputs.
4. Save new section outputs in their corresponding section directory.
5. Record relevant computational assumptions and package dependencies.
6. Validate outputs before using them in subsequent project stages.
7. Do not treat synthetic or repeated observations used for computational
   stress tests as additional independent financial observations.
8. Do not interpret generated catalogues as proof that every model has
   been independently retrained or re-estimated.

## Data and output integrity

Dataset catalogues identify file formats and inspect schemas where
supported. Some formats are intentionally not loaded automatically.
For example, pickle files are not deserialized by this inventory process.

The inventory records file presence and metadata. It does not establish
the economic validity, licensing status, completeness, or provenance of
every dataset. Those properties must be established from the relevant
data source and project records.

## Documentation generated by Section 10.9

The detailed catalogues and documentation are stored in:

`docs/section_10_09/`

Machine-readable inventories and validation outputs are stored in:

`outputs/section_10_09/tables/`

## Computational environment

The environment manifest records the Python runtime, platform and
available package versions at the time this section was executed.

See:

`docs/section_10_09/computational_environment.json`

## Documentation maintenance

Update the documentation catalogues after material changes to the
repository, dataset collection, notebook organization or computational
environment. Re-run the Section 10.9 inventory to regenerate the
machine-readable catalogues.

## Documentation status

Generated on: `2026-12-23T10:08:44.509266+00:00`

Project root: `/content/drive/MyDrive/MFDL-Finance`

This README is an inventory-based project document. It does not claim
that uninspected files, datasets, models or workflows have been validated.
