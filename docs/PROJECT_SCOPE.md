# Project Scope

## Approved baseline

AssetPulse AI is an **Industrial Asset Intelligence & Predictive Maintenance Platform** that covers
the operational lifecycle of a machine-learning system rather than ending at a model or dashboard.
This tracked document is the canonical public scope for the approved AssetPulse AI plan.

**Business objective:** detect equipment degradation early, provide evidence behind warnings,
support maintenance decisions, and continuously monitor model reliability.

**Primary workflow:** a maintenance engineer receives a warning, investigates historical sensor
readings, reviews risk scores and contributing signals, makes an inspection decision, and records
the outcome. The platform tracks prediction quality and reliability over time.

Any illustrative dashboard counts, risk percentages, sensor examples, RUL values, or recommendations
are fictional concepts—not experimental results or validated probabilities. Actual sensors and
actions depend on dataset and domain evidence.

## Technical rationale

The project combines time-series machine learning, predictive maintenance, data engineering, MLOps,
monitoring, backend services, human review, and cloud delivery in one controlled lifecycle. It is
applicable to equipment-intensive domains such as energy, manufacturing, utilities, mining,
transportation, and logistics. Public claims about third-party implementations or labor-market value
require independent authoritative evidence and are not part of this technical scope.

## Target lifecycle

The proposed architecture is:

1. historical industrial sensor data or clearly identified simulated replay;
2. ingestion, schema validation, quality checks, and missing-value handling;
3. rolling, lag, statistical, trend, and degradation features;
4. reproducible training and evaluation with versioned experiment evidence;
5. model serving and historical sensor replay;
6. risk scores, thresholds, and explanations;
7. maintenance investigation, inspection decisions, and reviewer feedback;
8. drift, delayed-label performance, false-alarm, and reliability monitoring; and
9. controlled candidate evaluation, promotion, and rollback.

Monitoring never authorizes automatic model replacement. Production ML requires validated data,
reusable transformations, versioned artifacts, serving contracts, and monitoring in addition to
notebook experiments.

## Proposed technology direction

The approved plan proposes Python 3.12, Pandas, NumPy, scikit-learn, LightGBM, an optional XGBoost
challenger, SHAP, MLflow, FastAPI, Pydantic, PostgreSQL, SQLAlchemy, Alembic, Redis, Dramatiq,
Next.js, React, TypeScript, Recharts, OpenTelemetry, Prometheus, Docker, GitHub Actions, Azure
Container Apps, and Bicep. These are introduced only when their milestone authorizes them.

Kafka or Azure Event Hubs and LSTM or temporal networks remain optional. Unnecessary LLMs,
LangChain, LangGraph, vector databases, Kubernetes, and technology added only for appearance are not
part of the baseline.

## Dataset and modeling decisions

NASA C-MAPSS is the proposed primary candidate for multivariate run-to-failure histories and RUL.
UCI AI4I 2020 is a possible tabular classification alternative but is less suitable for the primary
longitudinal workflow. Dataset selection is not finalized.

The following remain deliberately open until M03 inspection and evidence:

- dataset terms, authenticity, schema, and manageable subset;
- sensor meanings and target construction;
- prediction horizon and operational decision window;
- model architecture and performance goals; and
- whether RUL prediction is supported.

## Risk and scope protection

The project must address temporal leakage, rare failures and class imbalance, false alarms, useful
warning lead time, changing equipment behavior, controlled model replacement, and data authenticity.
Accuracy alone is not proof of operational usefulness. Inspection recommendations require evidence
and human review.

Important EDA, preprocessing, feature engineering, training, tuning, evaluation, and explainability
work is personally executed by the developer on the Mac. Relevant milestones provide downloadable
notebooks, share transformations with production code where practical, and preserve actual outputs.
Classical ML begins on CPU. MPS is used only for supported PyTorch workloads when justified and
benchmarked, with CPU fallback. CUDA is not installed for the Apple Silicon environment.

## Milestone 01 boundary

M01 establishes the repository foundation: Python packaging, uv locking, pytest, Ruff, mypy, local
CI configuration, documentation, and repository standards. It does not authorize datasets,
preprocessing, feature engineering, training, MLflow, services, databases, frontend work, Redis, or
Azure infrastructure. M02 is not authorized.

## Governance

- Preserve all 50 requirements, 11 milestones, nine learning areas, 12 acceptance checks, and 21
  planned notebooks.
- Track engineering and learning completion independently.
- Never fabricate model metrics, experimental evidence, test results, or production claims.
- Maintain professional GitHub ownership, truthful authorship, and implementation-specific messages.
- Apply the project MIT license to original project source and documentation only. Third-party
  datasets, models, media, and other assets retain their respective licenses and usage conditions.
- Never commit secrets, environments, checkpoints, large raw datasets or models, or local experiment
  stores.
- Do not commit, push, create a remote, deploy, or change scope without explicit authorization.
