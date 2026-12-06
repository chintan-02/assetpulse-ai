# Notebook Roadmap

## Coverage

The approved v1.1 curriculum contains 21 planned notebooks. All 21 are preserved below. These are
plans, not existing files or completed learning evidence.

| Measure | Count |
| --- | ---: |
| Approved notebook plans preserved | 21 of 21 |
| Notebook files implemented | 0 of 21 |
| Notebooks personally executed | 0 of 21 |
| Notebooks authorized in M01 | 0 of 21 |

## Approved notebook curriculum

| # | Notebook | Purpose | Milestone |
| ---: | --- | --- | --- |
| 1 | `01_dataset_understanding.ipynb` | Dataset structure, sensor meanings and target variables | M03 |
| 2 | `02_exploratory_data_analysis.ipynb` | Distributions, correlations, trends and visualizations | M03 |
| 3 | `03_data_quality_preprocessing.ipynb` | Missing values, duplicates, validation and cleaning | M03 |
| 4 | `04_time_series_analysis.ipynb` | Sensor behaviour and degradation patterns | M04 |
| 5 | `05_feature_engineering.ipynb` | Rolling windows, lag features and statistical features | M04 |
| 6 | `06_data_splitting_leakage.ipynb` | Training, validation and test splits | M04 |
| 7 | `07_baseline_models.ipynb` | Simple statistical and ML baselines | M04 |
| 8 | `08_anomaly_detection.ipynb` | Statistical methods and Isolation Forest | M05 |
| 9 | `09_predictive_model_training.ipynb` | LightGBM or XGBoost | M05 |
| 10 | `10_hyperparameter_tuning.ipynb` | Model optimization and validation | M05 |
| 11 | `11_remaining_useful_life.ipynb` | RUL prediction, if supported by dataset | M05 |
| 12 | `12_model_evaluation.ipynb` | Precision, recall, PR-AUC and error analysis | M05 |
| 13 | `13_threshold_optimization.ipynb` | False alarms and early warning lead time | M05 |
| 14 | `14_explainable_ai_shap.ipynb` | Model interpretation and contributing signals | M05 |
| 15 | `15_model_comparison.ipynb` | Baseline versus advanced models | M05 |
| 16 | `16_mlflow_experiment_tracking.ipynb` | Experiment tracking and artifacts | M06 |
| 17 | `17_model_registry.ipynb` | Model versioning and promotion | M06 |
| 18 | `18_inference_validation.ipynb` | Model loading and prediction consistency | M07 |
| 19 | `19_data_prediction_drift.ipynb` | Monitoring changing data distributions | M09 |
| 20 | `20_model_retraining.ipynb` | Controlled retraining and challenger evaluation | M09 |
| 21 | `21_final_ml_evaluation.ipynb` | Comprehensive final evaluation | M10 |

Milestone distribution: M03 has 3 notebooks, M04 has 4, M05 has 8, M06 has 2, M07 has 1, M09
has 2, and M10 has 1. M01, M02, M08, and M11 have no planned notebook in this baseline.

## Required notebook structure

Each relevant notebook includes objectives, theory and mathematics, architecture or data flow,
imports and hardware detection, preparation, implementation, training where applicable, evaluation
and plots, error analysis, exercises, interview practice, and engineering conclusions.

Notebooks must be downloadable `.ipynb` files and contain actual developer-executed work. They should
reuse tested production functions where practical to preserve training-serving consistency. Record
real outputs; never fabricate metrics. Add notebooks when justified without deleting an approved
topic.

Classical ML starts on CPU. MPS is reserved for supported PyTorch workloads when justified and must
have CPU fallback. MLX, LSTM, or other temporal networks are optional and evidence-driven. Benchmark
acceleration and do not install CUDA on the Apple Silicon development Mac.
