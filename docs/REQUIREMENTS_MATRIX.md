# Requirements Matrix

## Provenance and coverage

This matrix preserves the 42 locked requirements and eight approved v1.1 additions from the
approved baseline. The mappings for AP-43 through AP-50 are adopted from the approved reconciliation
source. All 50 requirements remain unaccepted until traceable evidence satisfies their applicable
milestones.

| Measure | Count |
| --- | ---: |
| Approved requirements preserved | 50 of 50 |
| Requirements with milestone mappings | 50 of 50 |
| Accepted requirements | 0 of 50 |
| Started or partially implemented | 3 of 50 |
| Not started | 47 of 50 |
| Optional requirements awaiting a decision | 2 of 50 |

Status meanings:

- **Not started:** no implementation or learning evidence is accepted.
- **Partial:** some local evidence exists, but the requirement spans future work or lacks required
  verification.
- **In progress:** the cumulative requirement has begun and must continue through later milestones.
- **Accepted:** all required engineering and learning evidence is approved. No requirement currently
  has this status.

## Complete approved matrix

| ID | Requirement | Milestone mapping | Priority | Engineering status | Learning status |
| --- | --- | --- | --- | --- | --- |
| AP-01 | Time-series data processing | M03–04 | Essential | Not started | Not started |
| AP-02 | Rolling windows and lag features | M04 | Essential | Not started | Not started |
| AP-03 | Sensor trends and degradation patterns | M04 | Essential | Not started | Not started |
| AP-04 | Statistical anomaly detection | M04–05 | Essential | Not started | Not started |
| AP-05 | Isolation Forest | M05 | Essential | Not started | Not started |
| AP-06 | LightGBM or XGBoost | M05 | Essential | Not started | Not started |
| AP-07 | Sensor data ingestion | M03, M07 | Essential | Not started | Not started |
| AP-08 | Data validation and missing values | M03 | Essential | Not started | Not started |
| AP-09 | Precision, recall and PR-AUC | M05, M10 | Essential | Not started | Not started |
| AP-10 | Early warning lead time | M05, M10 | Essential | Not started | Not started |
| AP-11 | Feature importance and SHAP | M05, M08 | High | Not started | Not started |
| AP-12 | MLflow experiment tracking | M06 | Essential | Not started | Not started |
| AP-13 | Model registry and versioning | M06 | Essential | Not started | Not started |
| AP-14 | Data drift detection | M09 | Essential | Not started | Not started |
| AP-15 | Prediction drift detection | M09 | Essential | Not started | Not started |
| AP-16 | Model performance monitoring | M09 | Essential | Not started | Not started |
| AP-17 | FastAPI backend | M07 | High | Not started | Not started |
| AP-18 | PostgreSQL database | M07 | High | Not started | Not started |
| AP-19 | Asynchronous background workers | M07 | High | Not started | Not started |
| AP-20 | Event processing, queues and retries | M07, M10 | High | Not started | Not started |
| AP-21 | System scalability | M02, M10–11 | High | Not started | Not started |
| AP-22 | Docker containerization | M11 | High | Not started | Not started |
| AP-23 | Azure deployment | M11 | High | Not started | Not started |
| AP-24 | CI/CD | M01, M11 | High | Partial: locked local checks and builds pass; CI actions are SHA-pinned, but hosted CI and M11 delivery remain | In progress; local workflow behavior verified, hosted execution pending |
| AP-25 | LSTM or temporal networks | M05 | Optional | Not started; inclusion decision pending | Not started |
| AP-26 | Kafka or Azure Event Hubs | M07, M11 | Optional | Not started; inclusion decision pending | Not started |
| AP-27 | Asset health monitoring dashboard | M08 | Required | Not started | Not started |
| AP-28 | Historical sensor replay | M07 | Required | Not started | Not started |
| AP-29 | Equipment risk scoring | M05, M07 | Required | Not started | Not started |
| AP-30 | Configurable alert thresholds | M05, M07 | Required | Not started | Not started |
| AP-31 | Evidence behind each warning | M05, M08 | Required | Not started | Not started |
| AP-32 | Recommended inspection actions | M08 | Required | Not started | Not started |
| AP-33 | Maintenance engineer review workflow | M08 | Required | Not started | Not started |
| AP-34 | Reviewer decisions and feedback | M08–09 | Required | Not started | Not started |
| AP-35 | Data leakage prevention | M03–05, M10 | Required | Not started | Not started |
| AP-36 | Class imbalance handling | M04–05 | Required | Not started | Not started |
| AP-37 | False alarm measurement and reduction | M05, M09–10 | Required | Not started | Not started |
| AP-38 | Controlled model retraining | M06, M09 | Required | Not started | Not started |
| AP-39 | Model promotion and rollback | M06, M10–11 | Required | Not started | Not started |
| AP-40 | Data provenance and authenticity | M03, M11 | Required | Not started | Not started |
| AP-41 | End-to-end model lifecycle | M03–11 | Required | Not started | Not started |
| AP-42 | Production security and reliability | M02, M10–11 | Required | Not started | Not started |
| AP-43 | Hands-on local data science and ML experimentation | M03–10 | Required | Not started | Not started |
| AP-44 | Downloadable Jupyter Notebooks for important ML learning tasks | M03–10 | Required | Not started | Not started |
| AP-45 | Hardware-aware training with supported Mac GPU acceleration and CPU fallback | M03–05, M10 | Required | Not started | Not started |
| AP-46 | Actual user-executed training and evaluation results | M03–06, M10 | Required | Not started | Not started |
| AP-47 | Notebook-to-production code consistency | M04–07, M10 | Required | Not started | Not started |
| AP-48 | Professional GitHub ownership and commit standards | M01–11 | Required | In progress: public/private boundaries, immutable action pins, and least privilege are documented; no commit, remote, or hosted evidence | In progress; local practices verified, authorized GitHub evidence pending |
| AP-49 | Cumulative engineering and learning notebook maintenance | M01–11 | Required | In progress: approved references, hardening decisions, and progress documents exist; ongoing through M11 | In progress; developer verification recorded, final M01 learning acceptance incomplete |
| AP-50 | Reproducible ML experiments and genuine evaluation evidence | M03–06, M09–10 | Required | Not started | Not started |

## Priority distribution

| Priority | Count |
| --- | ---: |
| Essential | 15 |
| High | 9 |
| Required | 24 |
| Optional | 2 |

## Acceptance and evidence rules

- Partial implementation is not acceptance.
- AP-24 cannot be accepted from local workflow configuration alone; hosted CI remains unverified and
  its M11 scope remains future work.
- AP-43 through AP-47 and AP-50 require hands-on developer execution and genuine evidence. Agent
  output cannot satisfy them.
- AP-48 requires truthful ownership, configured developer identity, professional commit history, and
  repository evidence when those actions are authorized.
- AP-49 is cumulative and cannot be completed before the final milestone.
- AP-25 and AP-26 remain in scope as optional decisions; they may not be silently deleted.
- Metrics, experiments, and production claims must link to actual reproducible evidence.
