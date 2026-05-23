#!/usr/bin/env python3
"""LikeC4 模型深层质量分析脚本

分析维度:
  1. 引用完整性 — 检测僵尸能力和孤立节点
  2. 覆盖度 — 功能点-能力域-能力的关联覆盖率
  3. 视图完整性 — 每个能力域/业务模块是否有对应视图
  4. 成熟度分布 — 各层级 maturity 分布统计
  5. 关系健康度 — 关系类型分布和缺失关系模式

用法:
  python scripts/analyze_model.py                    # 基础分析 (仅资产数据)
  python scripts/analyze_model.py --mcp              # 尝试通过 MCP 增强分析
  python scripts/analyze_model.py --mcp --port 1234  # 指定 MCP 端口
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

try:
    from common import Asset, load_assets, load_reviewed_relations, load_views, project_root_from_script
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from common import Asset, load_assets, load_reviewed_relations, load_views, project_root_from_script  # type: ignore


def analyze_zombie_capabilities(
    assets: list[Asset], relations: list[dict], assets_by_id: dict[str, Asset]
) -> list[str]:
    """检测没有被任何关系引用的能力（僵尸能力）"""
    referenced_ids: set[str] = set()
    for rel in relations:
        referenced_ids.add(str(rel.get("source", "")).strip())
        referenced_ids.add(str(rel.get("target", "")).strip())

    zombies = []
    for asset in assets:
        if asset.type == "capability" and asset.id not in referenced_ids:
            zombies.append(asset.id)
    return sorted(zombies)


def analyze_orphan_nodes(
    assets: list[Asset], relations: list[dict], assets_by_id: dict[str, Asset]
) -> list[str]:
    """检测完全孤立的节点"""
    connected: set[str] = set()
    for rel in relations:
        connected.add(str(rel.get("source", "")).strip())
        connected.add(str(rel.get("target", "")).strip())

    orphans = []
    for asset in assets:
        if asset.type in {"capability", "capability_domain", "function_point"}:
            if asset.id not in connected:
                orphans.append(asset.id)
    return sorted(orphans)


def analyze_coverage(
    assets: list[Asset], relations: list[dict], assets_by_id: dict[str, Asset]
) -> dict:
    """分析功能点与能力的关联覆盖率"""
    function_points = [a for a in assets if a.type == "function_point"]
    capabilities = [a for a in assets if a.type == "capability"]
    domains = [a for a in assets if a.type == "capability_domain"]

    # 功能点 → 能力: 看哪些 fp 通过关系关联到 cap/cd
    fp_links: dict[str, list[str]] = defaultdict(list)
    for rel in relations:
        src = str(rel.get("source", "")).strip()
        tgt = str(rel.get("target", "")).strip()
        if src in assets_by_id and assets_by_id[src].type == "function_point":
            fp_links[src].append(tgt)
        if tgt in assets_by_id and assets_by_id[tgt].type == "function_point":
            fp_links[tgt].append(src)

    linked_fps = [fp for fp in function_points if fp.id in fp_links]
    unlinked_fps = [fp for fp in function_points if fp.id not in fp_links]

    # 能力域 → 引用它的功能点
    domain_usage: dict[str, list[str]] = defaultdict(list)
    for rel in relations:
        src = str(rel.get("source", "")).strip()
        tgt = str(rel.get("target", "")).strip()
        src_type = assets_by_id.get(src, Asset("", "", "", "", "", Path(), {}, "")).type
        tgt_type = assets_by_id.get(tgt, Asset("", "", "", "", "", Path(), {}, "")).type
        if src_type == "capability_domain" and tgt_type == "function_point":
            domain_usage[src].append(tgt)
        if tgt_type == "capability_domain" and src_type == "function_point":
            domain_usage[tgt].append(src)

    return {
        "fp_total": len(function_points),
        "fp_linked": len(linked_fps),
        "fp_unlinked": [fp.id for fp in unlinked_fps],
        "fp_coverage_pct": round(len(linked_fps) / len(function_points) * 100, 1) if function_points else 0,
        "cap_total": len(capabilities),
        "domain_total": len(domains),
        "domain_usage": {d: len(fps) for d, fps in domain_usage.items()},
    }


def analyze_view_completeness(
    assets: list[Asset], views: list[dict], assets_by_id: dict[str, Asset]
) -> dict:
    """检查视图覆盖的完整性"""
    business_modules = [a for a in assets if a.type == "business_module"]
    capability_domains = [a for a in assets if a.type == "capability_domain"]

    # 从 views 的 includes 中提取被引用的 FQN
    covered_ids: set[str] = set()
    for vd in views:
        for inc in (vd.get("includes", []) or []):
            inc = str(inc).strip()
            # 如 "dfs.bm_proactive_service.*" → 提取 "bm_proactive_service"
            if inc.startswith("dfs."):
                parts = inc[len("dfs."):].rstrip(".*").split(".")
                if parts:
                    covered_ids.add(variable_name_to_id(parts[0]))

    uncovered_bms = [a.id for a in business_modules if a.id not in covered_ids]
    uncovered_cds = [a.id for a in capability_domains if a.id not in covered_ids]

    return {
        "total_views": len(views),
        "bm_total": len(business_modules),
        "bm_covered": len(business_modules) - len(uncovered_bms),
        "bm_uncovered": uncovered_bms,
        "cd_total": len(capability_domains),
        "cd_covered": len(capability_domains) - len(uncovered_cds),
        "cd_uncovered": uncovered_cds,
    }


def variable_name_to_id(var: str) -> str:
    """把 LikeC4 变量名转回 asset ID"""
    return var.replace("_", "-")


def analyze_maturity_distribution(assets: list[Asset]) -> dict:
    """分析各级别的成熟度分布"""
    dist: dict[str, Counter] = defaultdict(Counter)
    for asset in assets:
        maturity = str(asset.metadata.get("maturity", "unknown")).strip()
        dist[asset.type][maturity] += 1
    return {k: dict(v) for k, v in dist.items()}


def analyze_relation_health(relations: list[dict]) -> dict:
    """分析关系的健康度"""
    type_counts = Counter()
    source_type_counts = Counter()
    for rel in relations:
        type_counts[str(rel.get("type", "unknown"))] += 1
        source_type_counts[str(rel.get("source_type", "unknown"))] += 1
    return {
        "total": len(relations),
        "by_type": dict(type_counts),
        "by_source_type": dict(source_type_counts),
    }


def generate_report(
    assets: list[Asset],
    relations: list[dict],
    views: list[dict],
    mcp_available: bool = False,
) -> str:
    assets_by_id = {asset.id: asset for asset in assets}

    zombies = analyze_zombie_capabilities(assets, relations, assets_by_id)
    orphans = analyze_orphan_nodes(assets, relations, assets_by_id)
    coverage = analyze_coverage(assets, relations, assets_by_id)
    view_completeness = analyze_view_completeness(assets, views, assets_by_id)
    maturity = analyze_maturity_distribution(assets)
    rel_health = analyze_relation_health(relations)

    lines = [
        "# DFS 能力资产深层分析报告",
        "",
        f"分析时间：{Path.cwd()}",
        f"资产总数：{len(assets)}",
        f"关系总数：{rel_health['total']}",
        f"MCP 增强：{'是' if mcp_available else '否（仅资产数据分析）'}",
        "",
        "---",
        "",
    ]

    # 1. 关系健康度
    lines.extend([
        "## 一、关系健康度",
        "",
        "### 关系类型分布",
        "",
        "| 类型 | 数量 |",
        "|------|------|",
    ])
    for rtype, count in sorted(rel_health["by_type"].items(), key=lambda x: -x[1]):
        lines.append(f"| {rtype} | {count} |")
    lines.append("")

    # 2. 覆盖度分析
    lines.extend([
        "## 二、覆盖度分析",
        "",
        f"功能点总数：{coverage['fp_total']}",
        f"已被关联的功能点：{coverage['fp_linked']}（{coverage['fp_coverage_pct']}%）",
        f"未关联的功能点：{len(coverage['fp_unlinked'])}",
    ])
    if coverage["fp_unlinked"]:
        lines.extend(["", "未关联的功能点：", ""])
        for fp_id in coverage["fp_unlinked"]:
            name = assets_by_id.get(fp_id, Asset(fp_id, "", fp_id, "", "", Path(), {}, "")).name
            lines.append(f"- {fp_id}（{name}）")
    lines.append("")

    # 3. 僵尸能力
    lines.extend([
        "## 三、僵尸能力检测",
        "",
        f"未被任何关系引用的能力：{len(zombies)}",
    ])
    if zombies:
        for zid in zombies:
            name = assets_by_id.get(zid, Asset(zid, "", zid, "", "", Path(), {}, "")).name
            lines.append(f"- {zid}（{name}）")
    lines.append("")

    # 4. 孤立节点
    lines.extend([
        "## 四、孤立节点检测",
        "",
        f"完全孤立的功能点/能力域/能力：{len(orphans)}",
    ])
    if orphans:
        for oid in orphans:
            name = assets_by_id.get(oid, Asset(oid, "", oid, "", "", Path(), {}, "")).name
            lines.append(f"- {oid}（{name}）")
    lines.append("")

    # 5. 视图完整性
    lines.extend([
        "## 五、视图完整性",
        "",
        f"视图总数：{view_completeness['total_views']}",
        f"业务模块：{view_completeness['bm_covered']}/{view_completeness['bm_total']} 被视图覆盖",
        f"能力域：{view_completeness['cd_covered']}/{view_completeness['cd_total']} 被视图覆盖",
    ])
    if view_completeness["bm_uncovered"]:
        lines.append(f"\n未覆盖的业务模块：{', '.join(view_completeness['bm_uncovered'])}")
    if view_completeness["cd_uncovered"]:
        lines.append(f"\n未覆盖的能力域：{', '.join(view_completeness['cd_uncovered'])}")
    lines.append("")

    # 6. 成熟度分布
    lines.extend([
        "## 六、成熟度分布",
        "",
        "| 资产类型 | L1 | L2 | L3 | 未知 |",
        "|----------|----|----|----|------|",
    ])
    for atype in ["business_module", "function_point", "capability_domain", "capability"]:
        dist = maturity.get(atype, {})
        l1 = dist.get("L1", 0)
        l2 = dist.get("L2", 0)
        l3 = dist.get("L3", 0)
        unknown = sum(v for k, v in dist.items() if k not in {"L1", "L2", "L3"})
        lines.append(f"| {atype} | {l1} | {l2} | {l3} | {unknown} |")
    lines.append("")

    # 结论
    issues = []
    if zombies:
        issues.append(f"{len(zombies)} 个僵尸能力")
    if orphans:
        issues.append(f"{len(orphans)} 个孤立节点")
    if coverage["fp_unlinked"]:
        issues.append(f"{len(coverage['fp_unlinked'])} 个功能点未关联")
    if view_completeness["bm_uncovered"] or view_completeness["cd_uncovered"]:
        issues.append("部分模块/能力域未被视图覆盖")

    lines.extend([
        "## 七、结论",
        "",
        f"发现问题：{len(issues)} 类" if issues else "发现问题：无",
    ])
    for issue in issues:
        lines.append(f"- {issue}")
    if not issues:
        lines.append("模型状态良好。")
    lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description="LikeC4 模型深层分析")
    parser.add_argument("--mcp", action="store_true", help="尝试通过 LikeC4 MCP 增强分析")
    parser.add_argument("--port", type=int, default=33335, help="MCP HTTP 端口（默认 33335）")
    args = parser.parse_args()

    root = project_root_from_script()
    assets, errors = load_assets(root)
    if errors:
        print("资产加载错误：")
        for e in errors:
            print(f"  - {e}")
        return 1

    relations = load_reviewed_relations(root)
    views = load_views(root)

    mcp_available = False

    report = generate_report(assets, relations, views, mcp_available)
    output_path = root / "reports" / "model-analysis.md"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")
    print(f"分析报告已生成：{output_path.relative_to(root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
