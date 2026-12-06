# AssetPulse AI

AssetPulse AI is an industrial asset intelligence and predictive maintenance platform. This
repository currently contains the Milestone 01 engineering foundation only.

## Current scope

Milestone 01 establishes an installable Python package, deterministic dependency management,
automated quality checks, repository standards, and master documentation scaffolding. Dataset
integration, feature engineering, model development, experiment tracking, APIs, databases,
frontends, caching, and cloud infrastructure are intentionally out of scope.

The canonical project documentation defines 11 milestones, 50 requirements, nine learning areas,
12 milestone acceptance checks, and 21 planned notebooks. M01 engineering is locally verified but
remains unaccepted while final learning verification and hosted CI evidence are pending; M02 is not
authorized.

## Prerequisites

- macOS ARM64 or another Python-compatible development platform
- Python 3.12 (the local pin is in `.python-version`)
- [uv](https://docs.astral.sh/uv/)

## Development setup

`uv sync --locked` creates or updates the local `.venv` from the committed lockfile.

```shell
uv sync --locked
```

Run the complete local quality gate:

```shell
uv lock --check
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy src
uv run --locked pytest -v
uv build
git diff --check
```

Use `uv run ruff format .` to format Python files. Do not commit `.env`, `.venv`, raw data, trained
models, notebook checkpoints, or local experiment output.

## Package layout

The distribution is named `assetpulse-ai`; its import package is `assetpulse`. Milestone 01 exposes
only `assetpulse.__version__`. Domain boundaries will be introduced with the requirements that
justify them, rather than as empty placeholder packages.

## Project governance

- `AGENTS.md` defines repository-wide implementation rules.
- `docs/README.md` identifies the tracked canonical project documents.
- `docs/PROJECT_SCOPE.md` defines current boundaries.
- `docs/MASTER_ROADMAP.md` preserves the 11-milestone engineering and learning plan.
- `docs/REQUIREMENTS_MATRIX.md` tracks AP-01 through AP-50 and their approved mappings.
- `docs/NOTEBOOK_ROADMAP.md` preserves the 21-notebook curriculum.
- `docs/progress/` tracks public milestone status and approved scope changes.

Supplementary private references, personal study notes, knowledge-gap records, and handover material
are local-only and are not required to use or review the public repository.

Repository publication, remote creation, and deployment require explicit authorization and are not
performed by the documented setup or quality commands.

## License

AssetPulse AI source code is licensed under the [MIT License](LICENSE), copyright (c) 2026 Chintan
Patel. Future third-party datasets, pretrained models, media, and other external assets retain their
respective licenses and usage conditions; the project MIT license does not relicense those materials.
