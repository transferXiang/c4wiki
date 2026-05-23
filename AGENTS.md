# Repository Guidelines

## Project Structure & Module Organization

This repository is a local DFS capability asset governance toolchain. Asset source files live under `assets/`:

- `assets/business-modules/`: business scenario groups.
- `assets/function-points/`: user-facing or operational business scenarios.
- `assets/capability-domains/`: reusable capability domains.
- `assets/capabilities/`: concrete reusable capabilities.

Reviewed relationships are maintained in `relations/reviewed-relations.yaml`. AI candidates and rejected candidates belong in `relations/derived-relations.yaml` and `relations/rejected-relations.yaml`. Python scripts live in `scripts/`, tests in `tests/`, generated reports in `reports/`, and generated LikeC4 output in `likec4/`.

## Build, Test, and Development Commands

Run from the repository root:

```powershell
python scripts/validate_assets.py
```

Validates asset frontmatter, references, relationship endpoints, and writes `reports/quality-report.md`.

```powershell
python scripts/gen_likec4.py
```

Regenerates `likec4/dfs-capability-landscape.c4` from assets and reviewed relations.

```powershell
python -m unittest tests.test_toolchain -v
python -m py_compile scripts/common.py scripts/validate_assets.py scripts/gen_likec4.py
```

Runs regression tests and checks Python syntax.

## Coding Style & Naming Conventions

Use Python 3 with 4-space indentation and focused modules. Keep shared parsing/constants in `scripts/common.py`; keep validation and generation logic separate.

Asset filenames should be Chinese, for example `assets/function-points/智能提醒.md`. Asset `id` values must remain stable, lowercase, English, and dash-separated, such as `fp-smart-reminder`. Asset `type` values use full names: `business_module`, `function_point`, `capability_domain`, and `capability`.

## Testing Guidelines

Use `unittest`. Add tests to `tests/test_toolchain.py` when changing validation rules, asset coverage expectations, or LikeC4 generation behavior. Prefer tests that prove references stay valid and generated output includes expected labels or links.

## Commit & Pull Request Guidelines

Current commits use Conventional Commit style, for example `feat: initialize DFS capability asset MVP` and `feat: expand DFS business scene assets`. Use short imperative subjects with a scope implied by the changed files.

Before opening a PR or committing, run validation, tests, and C4 generation. PR descriptions should summarize asset count or relationship changes, mention generated files, and include screenshots when visual LikeC4 output changes.

## Agent-Specific Instructions

Do not edit generated LikeC4 manually. Change `assets/**/*.md` or `relations/reviewed-relations.yaml`, then regenerate. Preserve unrelated uncommitted work and avoid changing asset IDs unless all relations and tests are updated together.
