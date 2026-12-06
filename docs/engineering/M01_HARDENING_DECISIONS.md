# M01 Engineering Hardening Decisions

Status date: 2026-12-06

Scope: targeted hardening of the existing M01 foundation after mentor review and developer-executed
verification. This work does not authorize M02 or application features.

## Confirmed developer evidence

- Project interpreter: Python 3.12.16.
- Package manager: uv 0.13.13.
- Distribution version: `assetpulse-ai` 0.1.0.
- Import package: `assetpulse`, loaded from the installed `src/assetpulse/__init__.py` package.
- Both original package smoke tests passed before this hardening pass.
- `git check-ignore` demonstrated that the unanchored `models/` rule incorrectly ignored
  `src/assetpulse/ml/models/example.py`.

These are developer-executed observations, not ML evidence and not hosted-CI results.

## Decisions

### Semantic Python constraint comparison

Use `packaging.specifiers.SpecifierSet` instead of splitting and comparing raw strings. Python
requirement clauses are semantic metadata; clause order and insignificant whitespace must not make
equivalent constraints fail. A dedicated test covers reversed order and surrounding whitespace.

### Direct test dependency

Declare `packaging>=26,<27` in the development dependency group because the tests import it directly.
Do not rely on pytest's transitive dependency graph. The lockfile retains packaging 26.4 and all
other existing resolved versions.

### Root-scoped artifact ignores

Anchor local artifact paths as `/data/raw/`, `/artifacts/`, `/models/`, and `/mlruns/`. This continues
to protect repository-root datasets, model binaries, and experiment stores while allowing legitimate
nested Python packages such as `src/assetpulse/ml/models/`.

### Locked CI execution

Synchronize with `uv sync --locked --all-groups` and run linting, formatting, type checking, and
tests with `uv run --locked`. This prevents a quality step from silently rewriting dependency
resolution. Keep `uv lock --check` as an explicit synchronization guard.

### Package build verification

Run `uv build` in CI after the quality checks. Import smoke tests establish installed behavior in the
development environment; building additionally verifies that the source distribution and wheel can
be produced from declared packaging metadata.

### GitHub Actions supply-chain controls

- Pin `actions/checkout` v7.0.1 to immutable commit
  `3d3c42e5aac5ba805825da76410c181273ba90b1`.
- Pin `astral-sh/setup-uv` v10.4.2 to immutable commit
  `36300bab3f61b84e19f32b6bd26b7897f3c7e951`.
- Retain workflow-level `contents: read` permissions.
- Set `persist-credentials: false` because the workflow does not push or otherwise require retained
  repository credentials.
- Keep uv itself fixed at the developer-verified 0.13.13.

The action mappings were confirmed from official GitHub release pages and official Astral workflow
documentation. Hosted execution remains unverified until repository and push work is authorized.

### License metadata and distribution

Use the standardized PEP 639 project metadata fields `license = "MIT"` and
`license-files = ["LICENSE"]`. Hatchling 1.27.0 or later supports these fields. The root license
applies to original project source and documentation; third-party datasets and assets remain subject
to their own terms. Release verification must confirm the license text and metadata are present in
both source and wheel distributions.

## Explicit non-decisions

- No ML, data, service, database, frontend, Redis, or Azure dependency is introduced.
- No package boundary or application behavior is added.
- No action is taken on M02.
- No commit, push, remote creation, publication, or deployment is authorized.
