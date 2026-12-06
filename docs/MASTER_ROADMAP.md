# Master Roadmap

## Canonical status

This tracked document is the canonical public roadmap. Supplementary local planning and learning
sources may exist under ignored private paths, but the public project does not depend on them.

The approved plan contains 11 engineering milestones. Engineering and learning acceptance are
tracked independently. An implemented engineering foundation does not establish learning completion
or milestone acceptance.

| Measure | Status |
| --- | --- |
| Approved milestones preserved | 11 of 11 |
| Engineering milestones accepted | 0 of 11 |
| Learning milestones accepted | 0 of 11 |
| Active milestone | M01 only |
| Later-milestone authorization | Not granted |

## Approved 11-milestone roadmap

| Milestone | Build | Learn |
| --- | --- | --- |
| M01 Repository Foundation & Engineering Standards | Python environment, package structure, configuration, tests, linting, GitHub CI, docs | Python architecture, dependencies, modules, testing, Git |
| M02 System Architecture & Problem Definition | Requirements, domain model, diagrams, data contracts, threat model, ADRs | System design, APIs, DB design, security |
| M03 Dataset Selection & Data Engineering | Acquisition, EDA, schema, missing values, reproducible preprocessing | Pandas, NumPy, quality, ETL, time-series fundamentals |
| M04 Feature Engineering & Baseline Models | Rolling/lag features, leakage prevention, asset-level splits, baselines | Statistics, supervised ML, overfitting |
| M05 Advanced ML & Risk Evaluation | Compare models, tuning, anomaly detection, explanations, thresholds, lead time | LightGBM, XGBoost, Isolation Forest, SHAP, precision/recall |
| M06 MLOps & Reproducible Training | MLflow experiments, registry, lineage, pipelines, promotion criteria | MLOps lifecycle, model governance |
| M07 Backend, Model Serving & Sensor Replay | FastAPI, PostgreSQL, jobs, inference, replay, alerts | REST, SQL, async, idempotency, inference |
| M08 Dashboard & Maintenance Workflow | Asset trends, risk evidence, inspection decisions | React, Next.js, TypeScript, API integration, human review |
| M09 Production Monitoring & Observability | Drift, delayed-label evaluation, logs, metrics, recovery | Prometheus, observability, drift, retraining |
| M10 System Evaluation, Security & Reliability | Integration/load tests, validation, security, failures, rollback | Reliability, optimization, security, debugging |
| M11 Azure Deployment & Portfolio Release | Docker, IaC, CI/CD, staging, video, case study | Cloud, scalability, cost, interviews |

## Milestone 01 work breakdown

| Phase | Task | Engineering status | Learning status |
| --- | --- | --- | --- |
| M01.1 | Local environment and Git initialization | Verified locally | In progress |
| M01.2 | Repository structure and documentation | Reconciled to approved v1.1 baseline | In progress |
| M01.3 | Python environment and dependencies | Verified locally | In progress |
| M01.4 | Configuration and package structure | Verified locally | In progress |
| M01.5 | pytest, Ruff, and mypy | Verified locally | In progress |
| M01.6 | GitHub Actions CI | Workflow configured; hosted run unverified | In progress |
| M01.7 | Implementation review and verification | Mentor review and developer-executed verification complete | In progress |
| M01.8 | Code walkthrough and debugging | Hardening findings reproduced, corrected, and locally verified | In progress |
| M01.9 | Interview preparation and knowledge verification | Pending | Pending |
| M01.10 | Milestone acceptance | Pending | Pending |

M01 remains unaccepted until its mandatory acceptance checks are satisfied. M02 through M11 remain
not started and are included here for preservation, not implementation authorization.

## Sequencing and scope controls

- Introduce technologies only in their approved milestone.
- Dataset selection, sensor schema, prediction horizon, model architecture, and performance goals
  remain open until M03 evidence exists.
- AP-25 (LSTM or temporal networks) and AP-26 (Kafka or Azure Event Hubs) remain optional and require
  explicit inclusion or exclusion decisions.
- Monitoring informs controlled evaluation, promotion, and rollback; it does not automatically
  replace deployed models.
- No original milestone or requirement may be silently removed, merged, or renamed.
- No commit, push, remote creation, deployment, or transition to M02 occurs without authorization.
