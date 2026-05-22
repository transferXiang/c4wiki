# DFS 能力资产本地治理 MVP

这是一个本地运行的 DFS 能力资产治理工具链，用 Markdown 维护能力资产，用 YAML 维护正式关系，用 Python 脚本做校验和 LikeC4 生成。

## 目录说明

```text
assets/      资产主数据，按 business_module、function_point、capability_domain、capability 分类维护
relations/   关系数据，reviewed 为正式关系，derived 为 AI 候选关系
scripts/     本地校验和 LikeC4 生成脚本
likec4/      生成的 LikeC4 文件
reports/     本地质量报告
prompts/     AI 推导关系提示词
docs/        落地方案和实施计划
```

## 本地使用

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python scripts/validate_assets.py
python scripts/gen_likec4.py
npx likec4 start
```

## 维护流程

1. 在 `assets/**/*.md` 新增或修改资产。
2. 在 `relations/reviewed-relations.yaml` 维护人工确认后的正式关系。
3. 运行 `python scripts/validate_assets.py` 检查资产和关系质量。
4. 运行 `python scripts/gen_likec4.py` 生成能力关系图。
5. 使用 LikeC4 本地预览生成结果。

## 关键原则

- `assets/**/*.md` 是资产主数据。
- `relations/reviewed-relations.yaml` 是正式关系主数据。
- `relations/derived-relations.yaml` 只保存 AI 候选关系。
- `likec4/dfs-capability-landscape.c4` 是生成物，不建议手工修改。
