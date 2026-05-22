# DFS Capability Assets Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a runnable local MVP for DFS capability asset governance using Markdown assets, YAML relations, validation reports, and generated LikeC4 output.

**Architecture:** Markdown files are the asset source of truth and reviewed YAML relations are the relationship source of truth. Python scripts parse the files, validate integrity, write reports, and generate LikeC4 DSL as a derived artifact.

**Tech Stack:** Python 3, PyYAML, python-frontmatter, Markdown, YAML, LikeC4.

---

## File Structure

- Create `README.md`: concise user guide for maintaining assets and running scripts.
- Create `docs/landing-plan.md`: product-level landing plan in Chinese.
- Create `requirements.txt`: runtime dependencies for local scripts.
- Create `assets/**`: sample Markdown assets with YAML Frontmatter.
- Create `relations/*.yaml`: reviewed, derived, and rejected relation files.
- Create `prompts/derive-relations-prompt.md`: AI relation derivation prompt for later use.
- Create `scripts/common.py`: shared parsing and constants.
- Create `scripts/validate_assets.py`: asset and relation validation plus report generation.
- Create `scripts/gen_likec4.py`: LikeC4 file generation.
- Create `reports/.gitkeep`: keep report directory present.
- Generate `reports/quality-report.md`: validation output.
- Generate `likec4/dfs-capability-landscape.c4`: LikeC4 output.

## Tasks

### Task 1: Create Project Documentation

**Files:**
- Create: `README.md`
- Create: `docs/landing-plan.md`
- Create: `requirements.txt`

- [ ] **Step 1: Create concise README**

Write a README that explains the local MVP, directory layout, maintenance flow, and commands:

```markdown
# DFS 能力资产本地治理 MVP

这是一个本地运行的能力资产治理工具链，用 Markdown 维护资产，用 YAML 维护正式关系，用 Python 脚本做校验和 LikeC4 生成。

## 本地使用

\`\`\`bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python scripts/validate_assets.py
python scripts/gen_likec4.py
npx likec4 start
\`\`\`
```

- [ ] **Step 2: Create landing plan**

Create `docs/landing-plan.md` from the approved design with sections for goal, project structure, phases, first-version scope, and acceptance criteria.

- [ ] **Step 3: Create dependencies**

Create `requirements.txt`:

```text
PyYAML>=6.0.1
python-frontmatter>=1.1.0
```

### Task 2: Add Initial Asset and Relation Data

**Files:**
- Create: `assets/business-modules/*.md`
- Create: `assets/function-points/*.md`
- Create: `assets/capability-domains/*.md`
- Create: `assets/capabilities/*.md`
- Create: `relations/reviewed-relations.yaml`
- Create: `relations/derived-relations.yaml`
- Create: `relations/rejected-relations.yaml`
- Create: `prompts/derive-relations-prompt.md`

- [ ] **Step 1: Add representative assets**

Create a small, complete asset set:

```text
business_module: bm-self-service, bm-remote-service
function_point: fp-xiaoyi-entry, fp-self-diagnosis, fp-remote-log
capability_domain: cd-diagnosis, cd-log-evidence
capability: cap-diagnosis-orchestration, cap-fault-tree-engine, cap-log-collection
```

- [ ] **Step 2: Add reviewed relations**

Create formal relations that cover `contains`, `uses`, `belongs_to`, and `depends_on`.

- [ ] **Step 3: Add candidate/rejected relation placeholders**

Create valid empty YAML structures for future AI use.

- [ ] **Step 4: Add relation derivation prompt**

Create the prompt from the original design, scoped to YAML-only output.

### Task 3: Implement Validation

**Files:**
- Create: `scripts/common.py`
- Create: `scripts/validate_assets.py`
- Create: `reports/.gitkeep`

- [ ] **Step 1: Implement shared parsing**

`common.py` must scan Markdown assets, parse Frontmatter, load YAML relations, and expose constants for asset types, statuses, and relation types.

- [ ] **Step 2: Implement validation rules**

`validate_assets.py` must validate required fields, id format, uniqueness, function_point/business_module links, capability/capability_domain links, relation endpoints, relation types, and duplicate relations.

- [ ] **Step 3: Generate report**

Write `reports/quality-report.md` with errors, warnings, counts, and a pass/fail summary.

- [ ] **Step 4: Verify validation**

Run:

```bash
python scripts/validate_assets.py
```

Expected: exits with code 0 and writes a report with no errors.

### Task 4: Implement LikeC4 Generation

**Files:**
- Create: `scripts/gen_likec4.py`
- Create: `likec4/dfs-capability-landscape.c4`

- [ ] **Step 1: Implement generator**

Read assets and `relations/reviewed-relations.yaml`, group function_point under business_module and capability under capability_domain, and emit LikeC4 DSL.

- [ ] **Step 2: Generate output**

Run:

```bash
python scripts/gen_likec4.py
```

Expected: exits with code 0 and writes `likec4/dfs-capability-landscape.c4`.

- [ ] **Step 3: Re-run validation**

Run:

```bash
python scripts/validate_assets.py
```

Expected: exits with code 0.

### Task 5: Final Verification

**Files:**
- Modify generated files only if verification exposes concrete defects.

- [ ] **Step 1: Compile Python scripts**

Run:

```bash
python -m py_compile scripts/common.py scripts/validate_assets.py scripts/gen_likec4.py
```

Expected: no output and exit code 0.

- [ ] **Step 2: Confirm generated artifacts exist**

Run:

```bash
Test-Path reports/quality-report.md
Test-Path likec4/dfs-capability-landscape.c4
```

Expected: both return `True`.

- [ ] **Step 3: Summarize results**

Report changed files, verification commands, and any limitations such as LikeC4 preview not being started.
