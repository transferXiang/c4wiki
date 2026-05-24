# DFS 能力资产本地治理 MVP

这是一个本地运行的 DFS 能力资产治理工具链，用 Markdown 维护能力资产，用 YAML 维护正式关系和视图定义，用 Python 脚本做校验、分析和 LikeC4 生成。

## 目录说明

```text
assets/      资产主数据，按 business_module、function_point、capability_domain、capability 分类维护
relations/   关系数据（reviewed 为正式关系，derived 为 AI 候选关系，rejected 为废弃关系，views 为视图定义）
scripts/     本地校验、模型分析和 LikeC4 生成脚本
likec4/      生成的 LikeC4 文件
reports/     本地质量报告 + 模型深层分析报告
prompts/     AI 推导关系提示词
docs/        落地方案、MCP 治理文档
```

## 本地使用

```bash
# 首次配置
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# 日常工作流
python scripts/validate_assets.py    # ① 基础校验（frontmatter、引用、关系）
python scripts/analyze_model.py      # ② 深层分析（覆盖率、僵尸能力、视图完整性）
python scripts/gen_likec4.py         # ③ 生成 LikeC4 .c4 文件
npx likec4 start                     # ④ 本地预览
```

### MCP 增强分析（可选）

```bash
# 启动 LikeC4 MCP Server 后，可以增强 analyze_model.py 的分析能力
bash scripts/likec4_mcp.sh           # 启动 MCP Server (端口 33335)
python scripts/analyze_model.py --mcp  # 带 MCP 增强的深层分析
```

## 维护流程

1. 在 `assets/**/*.md` 新增或修改资产。
2. 在 `relations/reviewed-relations.yaml` 维护人工确认后的正式关系。
3. 如需调整视图，编辑 `relations/views.yaml`（视图定义）。
4. 运行 `python scripts/validate_assets.py` 检查资产基础质量。
5. 运行 `python scripts/analyze_model.py` 进行深层分析。
6. 运行 `python scripts/gen_likec4.py` 生成能力关系图。
7. 使用 `npx likec4 start` 本地预览生成结果。

## 工作流脚本

```bash
# 一键运行完整工作流
python scripts/run_all.py
```

## 关键原则

- `assets/**/*.md` 是资产主数据。
- `relations/reviewed-relations.yaml` 是正式关系主数据。
- `relations/views.yaml` 是视图定义主数据。
- `relations/derived-relations.yaml` 只保存 AI 候选关系。
- `likec4/dfs-capability-landscape.c4` 是生成物，**不可手工修改**。

## 生成的 LikeC4 DSL 特性

gen_likec4.py 会自动生成以下 DSL 特性：

- **specification**: element 定义 + tag 声明（business_scene, capability_layer, maturity_l1/l2/l3, deprecated）+ style 定义
- **global**: 共享谓词（production_capabilities, business_scene_elements, capability_layer_elements）
- **model**: 四层模型 + 标签标记 + 样式着色
- **views**: 18 个视图（含 index 全景），按业务模块和能力域拆分

视图定义独立维护在 `relations/views.yaml`，新增视图无需改动 Python 代码。
