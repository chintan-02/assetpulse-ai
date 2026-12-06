# AssetPulse AI Engineering Instructions

These instructions apply to the entire repository.

## Delivery boundaries

- Work only within the explicitly authorized milestone.
- Do not begin later milestones implicitly or create speculative architecture.
- Treat `docs/PROJECT_SCOPE.md`, `docs/MASTER_ROADMAP.md`, `docs/REQUIREMENTS_MATRIX.md`,
  `docs/LEARNING_ROADMAP.md`, and `docs/NOTEBOOK_ROADMAP.md` as the tracked canonical project
  documents. Supplementary local material under ignored private paths is not required for a clone.
- Preserve AP-01 through AP-50, all 11 milestones, nine learning areas, 12 acceptance checks, and 21
  planned notebooks. Optional AP-25 and AP-26 require an explicit inclusion or exclusion decision.
- Keep the package installable and the uv lockfile synchronized with `pyproject.toml`.
- Add package boundaries only when behavior or ownership justifies them; do not add empty modules.
- Never invent requirements, identifiers, roadmap content, metrics, test results, or experimental
  evidence.
- Do not mark a requirement or milestone accepted from partial implementation. AP-24 remains partial
  until hosted CI and its later delivery scope are evidenced; AP-48 and AP-49 are cumulative.

## Python standards

- Support the Python version range declared in `pyproject.toml` and preserve `.python-version`.
- Use the `src` package layout, type annotations, and small cohesive modules.
- Manage dependencies and commands through uv. Avoid unnecessary runtime dependencies.
- Ruff is the formatter and linter; mypy runs in strict mode; pytest is the test runner.
- Tests must verify externally meaningful behavior, not merely execute implementation lines.

## ML and notebook standards

- The developer personally executes important EDA, preprocessing, feature engineering, training,
  tuning, evaluation, and explainability experiments on their Mac.
- Relevant milestones must provide downloadable `.ipynb` notebooks and preserve consistency between
  notebooks and production code.
- Begin classical ML on CPU. Use Apple MPS only for supported PyTorch workloads when justified and
  benchmarked, retain CPU fallback, and do not install CUDA for the Apple Silicon development Mac.
- Track engineering completion separately from learning completion.
- Preserve architecture decisions, debugging explanations, and interview preparation material.
- A milestone's learning record must cover concepts, actual file and code walkthroughs, debugging,
  interview practice, knowledge gaps, and developer knowledge verification. Engineering completion
  alone never establishes learning completion.
- Never claim AP-43 through AP-47 or AP-50 from agent-generated work; they require actual
  developer-executed experiments and genuine evidence.

## Repository hygiene

- Never commit credentials, `.env`, virtual environments, notebook checkpoints, large raw datasets,
  trained models, local experiment stores, or unnecessary generated output.
- Use professional, implementation-specific documentation and commit messages.
- Maintain truthful authorship and contribution records, use the developer's configured Git identity,
  and avoid unnecessary AI branding or conversational comments.
- Do not commit, push, create a remote, or deploy without explicit authorization.
- Before an authorized commit, inspect untracked content and the staged diff; `git diff --check` alone
  does not inspect untracked files in a repository with no commits.
- Do not force-add or publish ignored private references, personal study records, knowledge-gap
  records, or handover documents without explicit developer approval and sanitization.

## Milestone acceptance

Before accepting any milestone, verify all 12 approved checks:

1. Assigned requirements are implemented or explicitly deferred with approval.
2. Architecture and design decisions are documented.
3. Actual implementation is reviewed.
4. Automated tests are executed successfully.
5. Edge cases are verified.
6. Security and reliability are addressed.
7. Code logic is explained.
8. Debugging scenarios are covered.
9. Interview questions and answers are covered.
10. Knowledge gaps are recorded.
11. The requirements matrix is updated.
12. Engineering and learning status are updated separately.

## Required checks

Before marking implementation work complete, run:

```shell
uv sync --locked
uv lock --check
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy src
uv run --locked pytest -v
uv build
git diff --check
git status --short
```

Record failures truthfully and do not claim checks that were not run.
