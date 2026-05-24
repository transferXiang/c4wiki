# Repository Guidelines

## Project Structure & Module Organization

This repository is a local DFS capability asset governance toolchain. Asset source files live under `assets/`:

- `assets/business-modules/`: business scenario groups.
- `assets/function-points/`: user-facing or operational business scenarios.
- `assets/capability-domains/`: reusable capability domains.
- `assets/capabilities/`: concrete reusable capabilities.

Reviewed relationships are maintained in `relations/reviewed-relations.yaml`. View definitions are in `relations/views.yaml`. AI candidates and rejected candidates belong in `relations/derived-relations.yaml` and `relations/rejected-relations.yaml`. Python scripts live in `scripts/`, tests in `tests/`, generated reports in `reports/`, and generated LikeC4 output in `likec4/`.

## Build, Test, and Development Commands

Run from the repository root:

```powershell
python scripts/validate_assets.py
```

Validates asset frontmatter, references, relationship endpoints, and writes `reports/quality-report.md`.

```powershell
python scripts/analyze_model.py
```

Deep analysis: zombie capabilities, orphan nodes, coverage, view completeness, maturity distribution. Writes `reports/model-analysis.md`. Use `--mcp` flag when LikeC4 MCP Server is running for enhanced analysis.

```powershell
python scripts/gen_likec4.py
```

Regenerates `likec4/dfs-capability-landscape.c4` from assets, reviewed relations, and view definitions (`relations/views.yaml`).

```powershell
python scripts/run_all.py
```

Runs validate → analyze → gen_likec4 in sequence.

```powershell
python -m unittest tests.test_toolchain -v
python -m py_compile scripts/common.py scripts/validate_assets.py scripts/gen_likec4.py scripts/analyze_model.py
```

Runs regression tests and checks Python syntax.

### LikeC4 MCP Server

```bash
bash scripts/likec4_mcp.sh          # Start MCP on port 33335
python scripts/analyze_model.py --mcp  # Run analysis with MCP enhancement
```

## Coding Style & Naming Conventions

Use Python 3 with 4-space indentation and focused modules. Keep shared parsing/constants in `scripts/common.py`; keep validation, analysis, and generation logic separate.

Asset filenames should be Chinese, for example `assets/function-points/智能提醒.md`. Asset `id` values must remain stable, lowercase, English, and dash-separated, such as `fp-smart-reminder`. Asset `type` values use full names: `business_module`, `function_point`, `capability_domain`, and `capability`.

View definitions use YAML in `relations/views.yaml`. Each view has `id`, `title`, `includes` (mandatory), plus optional `extends` and `excludes`.

## Testing Guidelines

Use `unittest`. Add tests to `tests/test_toolchain.py` when changing validation rules, asset coverage expectations, or LikeC4 generation behavior. Prefer tests that prove references stay valid and generated output includes expected labels or links.

## Commit & Pull Request Guidelines

Current commits use Conventional Commit style, for example `feat: initialize DFS capability asset MVP` and `feat: expand DFS business scene assets`. Use short imperative subjects with a scope implied by the changed files.

Before opening a PR or committing, run:
```powershell
python scripts/run_all.py
python -m unittest tests.test_toolchain -v
```

PR descriptions should summarize asset count or relationship changes, mention generated files, and include screenshots when visual LikeC4 output changes.

## Agent-Specific Instructions

Do not edit generated LikeC4 manually (`likec4/dfs-capability-landscape.c4`). Change `assets/**/*.md`, `relations/reviewed-relations.yaml`, or `relations/views.yaml`, then regenerate.

When adding new views, edit `relations/views.yaml` — the `gen_likec4.py` script reads from there.

The LikeC4 DSL skill (`likec4-dsl`) is available for writing correct DSL syntax including specification, model, views, predicates, tags, and styles. Invoke it when authoring or debugging `.c4` generation logic.
