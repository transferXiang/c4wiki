#!/usr/bin/env python3
"""重新整理 reviewed-relations.yaml，按关系类型分组并重新编号"""

import yaml
from pathlib import Path
from datetime import datetime

def main():
    yaml_path = Path(__file__).resolve().parents[1] / "relations" / "reviewed-relations.yaml"
    original = yaml_path.read_text(encoding="utf-8")
    data = yaml.safe_load(original)
    relations = data["relations"]

    print(f"Total relations: {len(relations)}")

    # Classify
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

    print(f"  contains (bm->fp):    {len(contains)}")
    print(f"  belongs_to (cap->cd):  {len(belongs_to)}")
    print(f"  cross-layer (fp<->cap): {len(cross_layer)}")
    print(f"  bm->cd uses:           {len(bm_uses_cd)}")

    # Sort within groups
    contains.sort(key=lambda r: (r["source"], r["target"]))
    belongs_to.sort(key=lambda r: (r["target"], r["source"]))
    cross_layer.sort(key=lambda r: (r["source"], r["target"]))
    bm_uses_cd.sort(key=lambda r: (r["source"], r["target"]))

    # Rebuild in order
    new_relations = contains + belongs_to + cross_layer + bm_uses_cd

    # Renumber
    for i, r in enumerate(new_relations):
        r["id"] = "rel-{:03d}".format(i + 1)

    # Write with sections
    lines = [
        "# DFS 能力资产关系数据",
        "#",
        "# 最后更新: {}".format(datetime.now().strftime("%Y-%m-%d %H:%M")),
        "# 关系总数: {}".format(len(new_relations)),
        "#",
        "# 组织方式:",
        "#   1. 业务模块 -> 功能点 (contains)              - 层级归属",
        "#   2. 能力 -> 能力域 (belongs_to)                - 层级归属",
        "#   3. 功能点 <-> 能力 (uses/depends_on/supports) - 跨层依赖",
        "#   4. 业务模块 -> 能力域 (uses)                  - 场景-能力域映射",
        "#",
        "relations:",
    ]

    # Section 1: contains
    lines.append("  # ============================================================")
    lines.append("  # 一、业务模块 -> 功能点 (contains)")
    lines.append("  # ============================================================")
    current_bm = None
    for r in [r for r in new_relations if r["type"] == "contains"]:
        if r["source"] != current_bm:
            current_bm = r["source"]
            lines.append("")
        lines.append("  - id: {}".format(r["id"]))
        lines.append("    source: {}".format(r["source"]))
        lines.append("    target: {}".format(r["target"]))
        lines.append("    type: {}".format(r["type"]))
        lines.append("    confidence: {}".format(r["confidence"]))
        lines.append("    source_type: {}".format(r["source_type"]))
        lines.append('    description: "{}"'.format(r["description"]))

    # Section 2: belongs_to
    lines.append("")
    lines.append("  # ============================================================")
    lines.append("  # 二、能力 -> 能力域 (belongs_to)")
    lines.append("  # ============================================================")
    current_cd = None
    for r in [r for r in new_relations if r["type"] == "belongs_to"]:
        if r["target"] != current_cd:
            current_cd = r["target"]
            lines.append("")
        lines.append("  - id: {}".format(r["id"]))
        lines.append("    source: {}".format(r["source"]))
        lines.append("    target: {}".format(r["target"]))
        lines.append("    type: {}".format(r["type"]))
        lines.append("    confidence: {}".format(r["confidence"]))
        lines.append("    source_type: {}".format(r["source_type"]))
        lines.append('    description: "{}"'.format(r["description"]))

    # Section 3: cross-layer
    lines.append("")
    lines.append("  # ============================================================")
    lines.append("  # 三、功能点 <-> 能力 (uses / depends_on / supports)")
    lines.append("  # ============================================================")
    current_type = None
    for r in [r for r in new_relations if r["type"] not in ("contains", "belongs_to") and not r["source"].startswith("bm-")]:
        if r["type"] != current_type:
            current_type = r["type"]
            lines.append("  # --- {} ---".format(current_type))
        lines.append("  - id: {}".format(r["id"]))
        lines.append("    source: {}".format(r["source"]))
        lines.append("    target: {}".format(r["target"]))
        lines.append("    type: {}".format(r["type"]))
        lines.append("    confidence: {}".format(r["confidence"]))
        lines.append("    source_type: {}".format(r["source_type"]))
        lines.append('    description: "{}"'.format(r["description"]))

    # Section 4: bm->cd uses
    lines.append("")
    lines.append("  # ============================================================")
    lines.append("  # 四、业务模块 -> 能力域 (uses)")
    lines.append("  # ============================================================")
    for r in bm_uses_cd:
        lines.append("  - id: {}".format(r["id"]))
        lines.append("    source: {}".format(r["source"]))
        lines.append("    target: {}".format(r["target"]))
        lines.append("    type: {}".format(r["type"]))
        lines.append("    confidence: {}".format(r["confidence"]))
        lines.append("    source_type: {}".format(r["source_type"]))
        lines.append('    description: "{}"'.format(r["description"]))

    lines.append("")
    output = "\n".join(lines)
    yaml_path.write_text(output, encoding="utf-8")
    print("Done! File rewritten with {} relations in 4 sections.".format(len(new_relations)))


if __name__ == "__main__":
    main()
