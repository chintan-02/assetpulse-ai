# Learning Roadmap

## Learning model

The learning track follows: understand, design, implement, review actual files, test, debug, practice
interview explanations, verify knowledge, and only then accept the learning milestone. Engineering
delivery and learning completion are independent; agent implementation cannot demonstrate developer
understanding.

Every milestone should explain what and why, internal operation, industry examples, architecture
choices, actual files and functions, troubleshooting, and realistic interview questions. Learning
packets should contain diagrams, beginner-to-advanced concepts, walkthroughs of three to eight
relevant files, a debugging playbook, and explain/trace/debug/implement interview practice.

## Nine approved learning areas

| Area | Approved topics |
| --- | --- |
| ML and data science | Regression, classification, anomaly detection, statistics, features, time series, RUL, tuning, imbalance, overfitting, leakage, evaluation |
| MLOps | Experiment tracking, registry, reproducibility, training-serving consistency, deployment, drift, retraining, promotion, rollback |
| Data engineering | ETL, ingestion, schema, missing data, temporal ordering, quality, lineage, replay |
| Python and backend | OOP, modules, types, patterns, FastAPI, REST, SQL, PostgreSQL, SQLAlchemy, Redis, jobs |
| System design | Boundaries, DB design, events, queues, retries, idempotency, scalability, caching, recovery |
| Frontend | React, Next.js, TypeScript, integration, state, charts |
| Cloud and DevOps | Linux, Git, Docker, GitHub Actions, CI/CD, Azure, Bicep, IaC |
| Observability and security | Logging, metrics, traces, OpenTelemetry, Prometheus, auth, secrets, debugging |
| Interview preparation | Concepts, coding, architecture, code tracing, debugging, trade-offs |

## Learning path by milestone

| Milestone | Learning focus |
| --- | --- |
| M01 | Python architecture, dependencies, modules, testing, Git |
| M02 | System design, APIs, DB design, security |
| M03 | Pandas, NumPy, quality, ETL, time-series fundamentals |
| M04 | Statistics, supervised ML, overfitting |
| M05 | LightGBM, XGBoost, Isolation Forest, SHAP, precision/recall |
| M06 | MLOps lifecycle and model governance |
| M07 | REST, SQL, async, idempotency, inference |
| M08 | React, Next.js, TypeScript, API integration, human review |
| M09 | Prometheus, observability, drift, retraining |
| M10 | Reliability, optimization, security, debugging |
| M11 | Cloud, scalability, cost, interviews |

## Hands-on ML rules

- The developer personally runs important EDA, preprocessing, feature engineering, training, tuning,
  evaluation, error analysis, and explainability experiments on the Mac.
- Record actual outputs and environment details; never fabricate measurements.
- Reuse tested production functions in notebooks where practical and explain any divergence.
- Begin classical ML on CPU. Use MPS only for supported PyTorch operations when justified, retain
  CPU fallback, and benchmark rather than assume acceleration.
- Notebook 11 and RUL learning remain conditional on the selected dataset.
- Preserve architecture decisions, actual debugging causes and fixes, and interview preparation.

## Twelve mandatory milestone acceptance checks

1. Assigned requirements implemented or explicitly deferred with approval.
2. Architecture and design decisions documented.
3. Actual implementation reviewed.
4. Automated tests executed successfully.
5. Edge cases verified.
6. Security and reliability addressed.
7. Code logic explained.
8. Debugging scenarios covered.
9. Interview questions and answers covered.
10. Knowledge gaps recorded.
11. Requirements matrix updated.
12. Engineering and learning status updated separately.

## Active recall and evidence

A suggested 20-minute cycle is five minutes each to redraw architecture, trace execution, answer an
interview question without reading, and record a knowledge gap. Each milestone's learning evidence
should include concepts, diagrams, commands or code, actual file walkthroughs, exact test results,
debugging evidence, interview practice, knowledge verification, and the next action.

## Current learning status

Learning milestones accepted: **0 of 11**. M01 evidence includes developer-executed verification of
the package, dependency workflow, tests, build, ignore behavior, and resolved engineering defects.
Final interview practice, active recall, and explicit learning acceptance remain incomplete. No ML
experiment or notebook execution is authorized in M01.
