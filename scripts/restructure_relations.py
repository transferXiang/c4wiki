#!/usr/bin/env python3
"""重构关系：移除 fp↔fp，转换为 fp→cd 或 fp→cap"""

import yaml
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "relations" / "reviewed-relations.yaml"

data = yaml.safe_load(SRC.read_text(encoding="utf-8"))
relations = data["relations"]

# ============================================================
# 新的转换关系：用 fp→cd/cap 替代原来的 fp→fp
# ============================================================
new_relations = [
    # fp-cloud-precision-push → fp-detection-repair-guidance [uses]
    # → 云侧精准推送使用主动感知能力域完成触达后的检测引导
    {"source": "fp-cloud-precision-push", "target": "cd-proactive-touch", "type": "uses",
     "description": "云侧精准推送使用主动感知与智能触达能力域承接触达后的检测引导。"},

    # fp-cross-device-proactive-service → fp-detection-repair-guidance [uses]
    {"source": "fp-cross-device-proactive-service", "target": "cd-proactive-touch", "type": "uses",
     "description": "跨设备主动服务使用主动感知能力域完成多设备风险触达后的检测引导。"},

    # fp-public-opinion-risk-warning → fp-detection-repair-guidance [uses]
    {"source": "fp-public-opinion-risk-warning", "target": "cd-proactive-touch", "type": "uses",
     "description": "风险预警与故障告知使用主动感知能力域承接后续检测和修复路径。"},

    # fp-smart-reminder → fp-detection-repair-guidance [uses]
    {"source": "fp-smart-reminder", "target": "cd-proactive-touch", "type": "uses",
     "description": "智能提醒使用主动感知能力域将触达用户转入检测与修复承接链路。"},

    # fp-detection-repair-guidance → fp-self-diagnosis [uses]
    # → 检测与修复引导需要诊断编排能力组织检测流程（self-diagnosis 已用 cap-diagnosis-orchestration）
    {"source": "fp-detection-repair-guidance", "target": "cap-diagnosis-orchestration", "type": "uses",
     "description": "检测与修复引导使用诊断编排与执行能力将用户转入自诊断和修复链路。"},

    # fp-detection-repair-guidance → fp-xiaoyi-entry [uses]
    # → 合并到上面的关系（都是通过 cap-diagnosis-orchestration 调度）
    # 不重复添加，cap-diagnosis-orchestration 已经承接了

    # fp-offline-data-recovery → fp-data-protection [depends_on]
    {"source": "fp-offline-data-recovery", "target": "cap-onsite-data-protection", "type": "depends_on",
     "description": "不开机数据恢复依赖数据保护能力降低维修过程中的数据丢失风险。"},

    # fp-ssd-mainboard-plug-and-play → fp-data-protection [depends_on]
    {"source": "fp-ssd-mainboard-plug-and-play", "target": "cap-onsite-data-protection", "type": "depends_on",
     "description": "SSD/主板即插即用依赖数据保护能力保障硬件更换后的数据保留。"},

    # fp-phone-follow-up-satisfaction → fp-user-feedback-loop [supports]
    {"source": "fp-phone-follow-up-satisfaction", "target": "cd-status-feedback", "type": "supports",
     "description": "电话回访支撑状态可见与反馈闭环能力域的服务质量回收。"},

    # fp-progress-notification → fp-user-feedback-loop [supports]
    {"source": "fp-progress-notification", "target": "cd-status-feedback", "type": "supports",
     "description": "问题进展通知支撑状态可见与反馈闭环能力域中的状态同步。"},

    # fp-repair-status-query → fp-service-status-visible [supports]
    {"source": "fp-repair-status-query", "target": "cd-status-feedback", "type": "supports",
     "description": "维修状态查询支撑状态可见与反馈闭环能力域的服务状态可见性。"},

    # fp-remote-service-continuity → (fp-remote-desktop, fp-remote-diagnosis-repair, fp-remote-log) [depends_on x3]
    # → 合并为一条 remote-service-continuity → cd-remote-collaboration
    {"source": "fp-remote-service-continuity", "target": "cd-remote-collaboration", "type": "uses",
     "description": "远程服务连续链路使用远程协同服务能力域完成桌面、诊断、日志的连续协同处理。"},

    # fp-sms-one-click-start → fp-remote-desktop [supports]
    # fp-sms-one-click-start → fp-remote-log [supports]
    # → 合并为 sms-one-click-start → cd-remote-collaboration
    {"source": "fp-sms-one-click-start", "target": "cd-remote-collaboration", "type": "supports",
     "description": "短信一键启动支撑远程协同服务能力域建立远程桌面和日志采集连接。"},

    # fp-plus8-capability-reuse → fp-cross-device-proactive-service [depends_on]
    {"source": "fp-plus8-capability-reuse", "target": "cd-multi-device-plus8", "type": "depends_on",
     "description": "+8 能力复用依赖多设备与+8能力复用能力域支撑多设备统一服务体验。"},
]

# ============================================================
# 移除所有 fp↔fp 关系
# ============================================================
old_count = len(relations)
relations = [r for r in relations if not (r["source"].startswith("fp-") and r["target"].startswith("fp-"))]
removed = old_count - len(relations)
print(f"移除 fp↔fp 关系: {removed} 条")

# ============================================================
# 添加新的转换关系（去重）
# ============================================================
existing = {(r["source"], r["target"], r["type"]) for r in relations}
added = 0
for nr in new_relations:
    key = (nr["source"], nr["target"], nr["type"])
    if key not in existing:
        relations.append({
            "source": nr["source"],
            "target": nr["target"],
            "type": nr["type"],
            "confidence": 1.0,
            "source_type": "human",
            "description": nr["description"],
        })
        existing.add(key)
        added += 1
    else:
        print(f"  跳过重复: {key}")
print(f"添加新关系: {added} 条")
print(f"净变化: {len(relations) - old_count}")

# ============================================================
# 重新分组和编号
# ============================================================
contains = []
belongs_to = []
cross_layer = []
bm_uses_cd = []

for r in relations:
    rtype = r["type"]
    src = r["source"]
    if rtype == "contains":
        contains.append(r)
    elif rtype == "belongs_to":
        belongs_to.append(r)
    elif rtype == "uses" and src.startswith("bm-"):
        bm_uses_cd.append(r)
    else:
        cross_layer.append(r)

contains.sort(key=lambda r: (r["source"], r["target"]))
belongs_to.sort(key=lambda r: (r["target"], r["source"]))
cross_layer.sort(key=lambda r: (r["source"], r["target"]))
bm_uses_cd.sort(key=lambda r: (r["source"], r["target"]))

new_relations_list = contains + belongs_to + cross_layer + bm_uses_cd

for i, r in enumerate(new_relations_list):
    r["id"] = f"rel-{i+1:03d}"

# ============================================================
# 写入文件
# ============================================================
lines = [
    "# DFS 能力资产关系数据",
    "#",
    f"# 最后更新: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
    f"# 关系总数: {len(new_relations_list)}",
    "#",
    "# 组织方式:",
    "#   1. 业务模块 -> 功能点 (contains)              - 层级归属",
    "#   2. 能力 -> 能力域 (belongs_to)                - 层级归属",
    "#   3. 功能点 <-> 能力 / 能力域 (uses/depends_on/supports) - 跨层依赖",
    "#   4. 业务模块 -> 能力域 (uses)                  - 场景-能力域映射",
    "#",
    "relations:",
]

# Section 1
lines.append("  # ============================================================")
lines.append("  # 一、业务模块 -> 功能点 (contains)")
lines.append("  # ============================================================")
current_bm = None
for r in [r for r in new_relations_list if r["type"] == "contains"]:
    if r["source"] != current_bm:
        current_bm = r["source"]
        lines.append("")
    lines.append(f"  - id: {r['id']}")
    lines.append(f"    source: {r['source']}")
    lines.append(f"    target: {r['target']}")
    lines.append(f"    type: {r['type']}")
    lines.append(f"    confidence: {r['confidence']}")
    lines.append(f"    source_type: {r['source_type']}")
    lines.append(f'    description: "{r["description"]}"')

# Section 2
lines.append("")
lines.append("  # ============================================================")
lines.append("  # 二、能力 -> 能力域 (belongs_to)")
lines.append("  # ============================================================")
current_cd = None
for r in [r for r in new_relations_list if r["type"] == "belongs_to"]:
    if r["target"] != current_cd:
        current_cd = r["target"]
        lines.append("")
    lines.append(f"  - id: {r['id']}")
    lines.append(f"    source: {r['source']}")
    lines.append(f"    target: {r['target']}")
    lines.append(f"    type: {r['type']}")
    lines.append(f"    confidence: {r['confidence']}")
    lines.append(f"    source_type: {r['source_type']}")
    lines.append(f'    description: "{r["description"]}"')

# Section 3
lines.append("")
lines.append("  # ============================================================")
lines.append("  # 三、功能点 <-> 能力 / 能力域 (uses / depends_on / supports)")
lines.append("  # ============================================================")
current_type = None
for r in [r for r in new_relations_list if r["type"] not in ("contains", "belongs_to") and not r["source"].startswith("bm-")]:
    if r["type"] != current_type:
        current_type = r["type"]
        lines.append(f"  # --- {current_type} ---")
    lines.append(f"  - id: {r['id']}")
    lines.append(f"    source: {r['source']}")
    lines.append(f"    target: {r['target']}")
    lines.append(f"    type: {r['type']}")
    lines.append(f"    confidence: {r['confidence']}")
    lines.append(f"    source_type: {r['source_type']}")
    lines.append(f'    description: "{r["description"]}"')

# Section 4
lines.append("")
lines.append("  # ============================================================")
lines.append("  # 四、业务模块 -> 能力域 (uses)")
lines.append("  # ============================================================")
for r in bm_uses_cd:
    lines.append(f"  - id: {r['id']}")
    lines.append(f"    source: {r['source']}")
    lines.append(f"    target: {r['target']}")
    lines.append(f"    type: {r['type']}")
    lines.append(f"    confidence: {r['confidence']}")
    lines.append(f"    source_type: {r['source_type']}")
    lines.append(f'    description: "{r["description"]}"')

lines.append("")
SRC.write_text("\n".join(lines), encoding="utf-8")
print(f"写入完成: {len(new_relations_list)} 条关系")
