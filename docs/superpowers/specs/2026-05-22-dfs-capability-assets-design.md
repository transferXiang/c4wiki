# DFS 能力资产本地治理 MVP 落地设计

## 目标

把现有《DFS 能力资产本地治理 MVP 方案》落成一个可运行、可维护、可逐步扩展的本地工具链。

第一版不做 Web 后台、数据库、权限系统和自动发布，只完成本地资产治理闭环：

```text
Markdown 资产文件
        ↓
本地校验
        ↓
人工维护正式关系
        ↓
生成 LikeC4 模型
        ↓
本地预览能力关系图
```

AI 推导关系在第一版只保留提示词和数据文件位置，不接入真实模型调用，避免在资产模型尚未稳定前引入额外复杂度。

## 项目结构

项目根目录采用以下结构：

```text
c4wiki/
├── assets/
│   ├── business-modules/
│   ├── function-points/
│   ├── capability-domains/
│   └── capabilities/
├── relations/
│   ├── reviewed-relations.yaml
│   ├── derived-relations.yaml
│   └── rejected-relations.yaml
├── likec4/
│   └── dfs-capability-landscape.c4
├── reports/
│   └── quality-report.md
├── scripts/
│   ├── common.py
│   ├── validate_assets.py
│   └── gen_likec4.py
├── prompts/
│   └── derive-relations-prompt.md
├── docs/
│   └── landing-plan.md
├── README.md
├── requirements.txt
└── 设计文档.md
```

## 数据模型

第一版只支持四类资产：

| 类型 | 含义 | 目录 |
|---|---|---|
| business_module | 业务模块 | `assets/business-modules/` |
| function_point | 功能点 | `assets/function-points/` |
| capability_domain | 能力域 | `assets/capability-domains/` |
| capability | 具体能力 | `assets/capabilities/` |

所有资产使用 Markdown 文件维护，文件开头必须包含 YAML Frontmatter。

通用必填字段：

```yaml
id: fp-xiaoyi-entry
type: function_point
name: 有问题找小艺
status: active
description: 用户通过小艺发起问题求助，并进入诊断、修复或反馈流程。
```

类型专属字段：

- `function_point` 必须包含 `business_module`，指向一个 `business_module` 资产。
- `capability` 必须包含 `capability_domain`，指向一个 `capability_domain` 资产。
- `capability` 可选包含 `maturity`，例如 `L1`、`L2`、`L3`。

## 关系模型

正式关系以 `relations/reviewed-relations.yaml` 为准。AI 候选关系和拒绝关系分开保存，第一版不自动合并。

正式关系格式：

```yaml
relations:
  - id: rel-001
    source: bm-self-service
    target: fp-xiaoyi-entry
    type: contains
    confidence: 1.0
    source_type: human
    description: 自服务业务模块包含“有问题找小艺”功能点。
```

第一版允许的关系类型：

| 类型 | 用法 |
|---|---|
| contains | business_module contains function_point |
| belongs_to | capability belongs_to capability_domain |
| uses | function_point uses capability |
| depends_on | capability depends_on capability |
| supports | capability supports function_point |
| extends | capability extends capability |

第一版推荐优先使用 `business_module contains function_point`、`function_point uses capability`、`capability belongs_to capability_domain` 三类关系，减少图谱噪声。

## 脚本边界

### `scripts/common.py`

负责通用读写逻辑：

- 读取 Markdown Frontmatter。
- 扫描 `assets/**/*.md`。
- 读取关系 YAML。
- 提供 id、类型、状态、关系类型常量。

### `scripts/validate_assets.py`

负责校验资产和关系，并生成 `reports/quality-report.md`。

校验项：

- Frontmatter 可解析。
- 必填字段存在。
- `id` 全局唯一。
- `id` 只能包含小写英文、数字和短横线。
- `type` 属于 business_module、function_point、capability_domain、capability。
- `status` 属于 active、planned、deprecated。
- `function_point` 的 `business_module` 指向存在的 `business_module`。
- `capability` 的 `capability_domain` 指向存在的 `capability_domain`。
- 关系 source 和 target 存在。
- 关系 type 属于允许列表。
- 重复关系告警。

### `scripts/gen_likec4.py`

负责从资产和正式关系生成 `likec4/dfs-capability-landscape.c4`。

生成规则：

- 只读取 `relations/reviewed-relations.yaml`。
- `business_module` 和 `capability_domain` 生成 LikeC4 `domain`。
- `function_point` 和 `capability` 生成 LikeC4 `capability`。
- 资产 `id` 转变量名时把 `-` 替换为 `_`。
- `contains` 和 `belongs_to` 尽量转成层级结构。
- `uses`、`depends_on`、`supports`、`extends` 转成关系连线。

## 初始样例资产

第一版放入最小但完整的一组样例：

- `business_module`：自服务、远程服务
- `function_point`：有问题找小艺、自诊断与修复、远程日志
- `capability_domain`：诊断能力域、日志与证据能力域
- `capability`：诊断编排与执行能力、故障树引擎能力、日志采集与证据链能力

这组样例足够验证：

- business_module contains function_point
- function_point uses capability
- capability belongs_to capability_domain
- capability depends_on capability
- LikeC4 层级和关系生成

## 使用流程

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

python scripts/validate_assets.py
python scripts/gen_likec4.py
npx likec4 start
```

## 验收标准

第一版完成后必须满足：

1. 能通过 Markdown 新增资产。
2. 能运行 `python scripts/validate_assets.py` 生成质量报告。
3. 校验脚本能发现缺字段、重复 id、非法关系、断裂引用。
4. 能运行 `python scripts/gen_likec4.py` 生成 `.c4` 文件。
5. LikeC4 文件只来自资产和正式关系，不手工维护。
6. README 能说明团队如何维护资产、关系和图谱。
7. AI 推导边界清楚：第一版只有提示词和候选关系文件，不自动改正式关系。

## 暂不做

第一版明确不做：

- Web 管理后台。
- 数据库。
- 权限和审批。
- GitHub Pages 发布。
- 自动调用 AI 生成关系。
- 自动合并 AI 候选关系。
- 复杂知识图谱和指标看板。

## 风险与控制

| 风险 | 控制方式 |
|---|---|
| 关系方向混乱 | 第一版优先使用 contains、uses、belongs_to |
| LikeC4 图过乱 | 初始资产控制在 10 个以内 |
| AI 误导资产库 | 第一版不接入自动 AI 调用 |
| 文档和脚本脱节 | README 只记录实际可运行命令 |
| 后续资产膨胀 | 通过质量报告发现孤岛资产和断裂关系 |
