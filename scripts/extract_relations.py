#!/usr/bin/env python3
"""Extract candidate asset relationships into a review report."""

from __future__ import annotations

import re
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Any

try:
    from .common import (
        Asset,
        load_assets,
        load_derived_relations,
        load_reviewed_relations,
        load_yaml_file,
        project_root_from_script,
    )
except ImportError:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from common import (  # type: ignore
        Asset,
        load_assets,
        load_derived_relations,
        load_reviewed_relations,
        load_yaml_file,
        project_root_from_script,
    )


@dataclass(frozen=True)
class ActorDefinition:
    id: str
    name: str
    relation: str
    aliases: tuple[str, ...]


@dataclass(frozen=True)
class CandidateRelation:
    source: str
    target: str
    relation: str
    confidence: float
    source_type: str
    description: str
    evidence: str
    source_file: str
    c4_file: str
    status: str = "new"


@dataclass(frozen=True)
class ExtractionResult:
    assets: list[Asset]
    candidate_relations: list[CandidateRelation]
    suggested_actors: list[ActorDefinition]
    invalid_reviewed_relations: list[dict[str, Any]]
    duplicate_candidates: dict[tuple[str, str, str], int]


ACTORS = (
    ActorDefinition("actor-customer", "用户", "uses", ("终端用户", "用户", "客户")),
    ActorDefinition("actor-customer-service", "客服", "operates", ("人工客服", "客服人员", "客服侧", "座席", "热线", "客服")),
    ActorDefinition(
        "actor-service-center-engineer",
        "网点工程师",
        "maintains",
        ("网点工程师", "维修工程师", "服务工程师", "网点人员", "工程师", "网点"),
    ),
    ActorDefinition("actor-operations", "运营人员", "operates", ("运营人员", "平台运营", "服务运营", "运营")),
    ActorDefinition("actor-admin", "管理员", "operates", ("管理员", "管理人员", "审核人员", "人工审核")),
    ActorDefinition("actor-third-party", "三方服务方", "uses", ("第三方", "三方", "生态伙伴", "合作伙伴")),
)

RELATION_WORDS = {
    "depends_on": ("依赖", "前置", "需要", "基于"),
    "supports": ("支撑", "支持", "承接"),
    "extends": ("扩展", "复用"),
    "uses": ("使用", "调用", "进入", "拉起", "关联", "连接", "触达"),
}


def _asset_text(asset: Asset) -> str:
    return "\n".join([asset.name, asset.description, asset.body])


def _compact(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def _evidence(text: str, needle: str) -> str:
    compact = _compact(text)
    index = compact.find(needle)
    if index < 0:
        return compact[:120]
    start = max(0, index - 45)
    end = min(len(compact), index + len(needle) + 75)
    return compact[start:end]


def _relation_from_context(evidence: str, default: str = "uses") -> str:
    for relation, words in RELATION_WORDS.items():
        if any(word in evidence for word in words):
            return relation
    return default


def _c4_file_for_relation(source_type: str, target_type: str, relation: str) -> str:
    if source_type == "actor" and target_type == "function_point":
        return "likec4/actors-function-points.c4"
    if source_type == "business_module" and target_type == "function_point":
        return "likec4/business-modules.c4"
    if source_type == "function_point":
        return "likec4/function-points.c4"
    if source_type == "capability" and target_type == "capability_domain":
        return "likec4/capability-domains.c4"
    if source_type == "capability" and target_type == "capability":
        return "likec4/capability-dependencies.c4"
    return "likec4/dfs-capability-landscape.c4"


def _dedupe(relations: list[CandidateRelation]) -> tuple[list[CandidateRelation], dict[tuple[str, str, str], int]]:
    best: dict[tuple[str, str, str], CandidateRelation] = {}
    counts: Counter[tuple[str, str, str]] = Counter()
    for relation in relations:
        key = (relation.source, relation.target, relation.relation)
        counts[key] += 1
        existing = best.get(key)
        if existing is None or relation.confidence > existing.confidence:
            best[key] = relation
    duplicates = {key: count for key, count in counts.items() if count > 1}
    return sorted(best.values(), key=lambda rel: (rel.c4_file, rel.source, rel.target, rel.relation)), duplicates


def _load_rejected_edges(root: Path) -> set[tuple[str, str, str]]:
    data = load_yaml_file(root / "relations" / "rejected-relations.yaml", {"rejected_relations": []})
    raw = data.get("rejected_relations", [])
    if not isinstance(raw, list):
        return set()
    return {
        (str(rel.get("source", "")).strip(), str(rel.get("target", "")).strip(), str(rel.get("type", "")).strip())
        for rel in raw
        if isinstance(rel, dict)
    }


def _with_status(
    relations: list[CandidateRelation],
    reviewed_edges: set[tuple[str, str, str]],
    derived_edges: set[tuple[str, str, str]],
    rejected_edges: set[tuple[str, str, str]],
) -> list[CandidateRelation]:
    updated = []
    for relation in relations:
        key = (relation.source, relation.target, relation.relation)
        if key in reviewed_edges:
            status = "reviewed"
        elif key in derived_edges:
            status = "derived"
        elif key in rejected_edges:
            status = "rejected"
        else:
            status = "new"
        updated.append(
            CandidateRelation(
                relation.source,
                relation.target,
                relation.relation,
                relation.confidence,
                relation.source_type,
                relation.description,
                relation.evidence,
                relation.source_file,
                relation.c4_file,
                status,
            )
        )
    return updated


def extract_candidate_relations(root: Path) -> ExtractionResult:
    assets, errors = load_assets(root)
    if errors:
        raise ValueError("\n".join(errors))

    assets_by_id = {asset.id: asset for asset in assets}
    assets_by_type: dict[str, list[Asset]] = defaultdict(list)
    for asset in assets:
        assets_by_type[asset.type].append(asset)

    reviewed = load_reviewed_relations(root)
    reviewed_edges = {
        (str(rel.get("source", "")).strip(), str(rel.get("target", "")).strip(), str(rel.get("type", "")).strip())
        for rel in reviewed
    }
    derived = load_derived_relations(root)
    derived_edges = {
        (str(rel.get("source", "")).strip(), str(rel.get("target", "")).strip(), str(rel.get("type", "")).strip())
        for rel in derived
    }
    rejected_edges = _load_rejected_edges(root)

    raw: list[CandidateRelation] = []

    for asset in assets_by_type["function_point"]:
        business_module = str(asset.metadata.get("business_module", "")).strip()
        if business_module:
            raw.append(
                CandidateRelation(
                    business_module,
                    asset.id,
                    "contains",
                    1.0,
                    "frontmatter",
                    f"{assets_by_id.get(business_module, asset).name} 包含 {asset.name}。",
                    f"frontmatter.business_module: {business_module}",
                    str(asset.path.as_posix()),
                    "likec4/business-modules.c4",
                )
            )

    for asset in assets_by_type["capability"]:
        capability_domain = str(asset.metadata.get("capability_domain", "")).strip()
        if capability_domain:
            raw.append(
                CandidateRelation(
                    asset.id,
                    capability_domain,
                    "belongs_to",
                    1.0,
                    "frontmatter",
                    f"{asset.name} 归属 {assets_by_id.get(capability_domain, asset).name}。",
                    f"frontmatter.capability_domain: {capability_domain}",
                    str(asset.path.as_posix()),
                    "likec4/capability-domains.c4",
                )
            )

    mention_targets = [
        target
        for target in assets
        if target.type in {"function_point", "capability_domain", "capability"}
    ]
    for source in assets_by_type["function_point"]:
        source_text = _asset_text(source)
        for target in mention_targets:
            if source.id == target.id or not target.name:
                continue
            if target.name not in source_text:
                continue
            ev = _evidence(source_text, target.name)
            relation = _relation_from_context(ev)
            confidence = 0.9 if target.type == "capability" else 0.75
            raw.append(
                CandidateRelation(
                    source.id,
                    target.id,
                    relation,
                    confidence,
                    "text-mention",
                    f"{source.name} 文本中提到 {target.name}，建议建立 {relation} 关系。",
                    ev,
                    str(source.path.as_posix()),
                    _c4_file_for_relation(source.type, target.type, relation),
                )
            )

    for source in assets_by_type["capability"]:
        source_text = _asset_text(source)
        for target in assets_by_type["capability"]:
            if source.id == target.id or not target.name or target.name not in source_text:
                continue
            ev = _evidence(source_text, target.name)
            relation = _relation_from_context(ev, default="depends_on")
            raw.append(
                CandidateRelation(
                    source.id,
                    target.id,
                    relation,
                    0.8,
                    "text-mention",
                    f"{source.name} 文本中提到 {target.name}，建议建立能力间 {relation} 关系。",
                    ev,
                    str(source.path.as_posix()),
                    "likec4/capability-dependencies.c4",
                )
            )

    for fp in assets_by_type["function_point"]:
        text = _asset_text(fp)
        for actor in ACTORS:
            matched_alias = next((alias for alias in actor.aliases if alias in text), "")
            if not matched_alias:
                continue
            ev = _evidence(text, matched_alias)
            confidence = 0.9 if matched_alias in actor.aliases[:3] else 0.75
            raw.append(
                CandidateRelation(
                    actor.id,
                    fp.id,
                    actor.relation,
                    confidence,
                    "actor-keyword",
                    f"{actor.name} 与功能点 {fp.name} 存在 {actor.relation} 关系。",
                    ev,
                    str(fp.path.as_posix()),
                    "likec4/actors-function-points.c4",
                )
            )

    deduped, duplicates = _dedupe(raw)
    relations = _with_status(deduped, reviewed_edges, derived_edges, rejected_edges)

    invalid_reviewed = []
    for relation in reviewed:
        source = str(relation.get("source", "")).strip()
        target = str(relation.get("target", "")).strip()
        if source not in assets_by_id or target not in assets_by_id:
            invalid_reviewed.append(relation)

    return ExtractionResult(
        assets=assets,
        candidate_relations=relations,
        suggested_actors=list(ACTORS),
        invalid_reviewed_relations=invalid_reviewed,
        duplicate_candidates=duplicates,
    )


def _asset_label(assets_by_id: dict[str, Asset], asset_id: str) -> str:
    asset = assets_by_id.get(asset_id)
    return f"{asset_id}（{asset.name}）" if asset else asset_id


def _render_relation_table(relations: list[CandidateRelation], assets_by_id: dict[str, Asset]) -> list[str]:
    lines = [
        "| 状态 | Source | Relation | Target | 置信度 | 证据 | 建议 C4 文件 |",
        "|---|---|---|---|---:|---|---|",
    ]
    for rel in relations:
        evidence = rel.evidence.replace("|", "/")
        if len(evidence) > 120:
            evidence = evidence[:117] + "..."
        lines.append(
            f"| {rel.status} | {_asset_label(assets_by_id, rel.source)} | {rel.relation} | "
            f"{_asset_label(assets_by_id, rel.target)} | {rel.confidence:.2f} | {evidence} | {rel.c4_file} |"
        )
    return lines


def render_report(result: ExtractionResult) -> str:
    assets_by_id = {asset.id: asset for asset in result.assets}
    type_counts = Counter(asset.type for asset in result.assets)
    relation_counts = Counter(rel.relation for rel in result.candidate_relations)
    status_counts = Counter(rel.status for rel in result.candidate_relations)
    c4_counts = Counter(rel.c4_file for rel in result.candidate_relations)

    lines = [
        "# DFS 实体关系重新提取报告",
        "",
        "本报告用于审查候选关系；`reviewed` 表示人工确认关系，`derived` 表示已落入 AI 候选关系文件。",
        "",
        "## 一、实体概览",
        "",
        f"- 资产总数：{len(result.assets)}",
        f"- 业务模块：{type_counts['business_module']}",
        f"- 功能点：{type_counts['function_point']}",
        f"- 能力域：{type_counts['capability_domain']}",
        f"- 能力：{type_counts['capability']}",
        f"- 建议新增角色：{len(result.suggested_actors)}",
        "",
        "### 建议新增角色实体",
        "",
        "| 角色 ID | 名称 | 默认关系 | 识别词 |",
        "|---|---|---|---|",
    ]
    for actor in result.suggested_actors:
        lines.append(f"| {actor.id} | {actor.name} | {actor.relation} | {', '.join(actor.aliases)} |")

    lines.extend(
        [
            "",
            "## 二、关系提取概览",
            "",
            f"- 候选关系总数：{len(result.candidate_relations)}",
            f"- 已在 reviewed 中存在：{status_counts['reviewed']}",
            f"- 已在 derived 中存在：{status_counts['derived']}",
            f"- 新候选：{status_counts['new']}",
            f"- 命中过 rejected：{status_counts['rejected']}",
            f"- 去重合并的重复候选边：{len(result.duplicate_candidates)}",
            "",
            "### 按关系类型统计",
            "",
            "| 关系类型 | 数量 |",
            "|---|---:|",
        ]
    )
    for relation, count in sorted(relation_counts.items()):
        lines.append(f"| {relation} | {count} |")

    lines.extend(["", "### 按建议 C4 文件统计", "", "| 建议 C4 文件 | 关系数 |", "|---|---:|"])
    for c4_file, count in sorted(c4_counts.items()):
        lines.append(f"| {c4_file} | {count} |")

    grouped: dict[str, list[CandidateRelation]] = defaultdict(list)
    for relation in result.candidate_relations:
        grouped[relation.c4_file].append(relation)

    section_titles = {
        "likec4/actors-function-points.c4": "三、角色到功能点关系",
        "likec4/business-modules.c4": "四、业务模块到功能点关系",
        "likec4/function-points.c4": "五、功能点相关关系",
        "likec4/capability-domains.c4": "六、能力到能力域关系",
        "likec4/capability-dependencies.c4": "七、能力间依赖关系",
        "likec4/dfs-capability-landscape.c4": "八、其他全局关系",
    }
    for c4_file in section_titles:
        relations = grouped.get(c4_file, [])
        lines.extend(["", f"## {section_titles[c4_file]}", "", f"关系数：{len(relations)}", ""])
        if relations:
            lines.extend(_render_relation_table(relations, assets_by_id))
        else:
            lines.append("暂无。")

    lines.extend(["", "## 九、失效 reviewed 关系", ""])
    if result.invalid_reviewed_relations:
        for rel in result.invalid_reviewed_relations:
            lines.append(
                f"- {rel.get('id', '')}: {rel.get('source', '')} -> {rel.get('target', '')} ({rel.get('type', '')})"
            )
    else:
        lines.append("暂无。")

    lines.extend(
        [
            "",
            "## 十、建议落地顺序",
            "",
            "1. 先人工审查 `status = new` 且置信度不低于 0.80 的角色-功能点、功能点-能力关系。",
            "2. 将确认后的关系写入 `relations/derived-relations.yaml` 或迁移到 `relations/reviewed-relations.yaml`。",
            "3. 再扩展资产类型 `actor` 与关系类型 `operates`、`maintains` 的校验规则。",
            "4. 最后改造 `scripts/gen_likec4.py`，输出 `actors-function-points.c4` 等拆分文件。",
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    root = project_root_from_script()
    result = extract_candidate_relations(root)
    output = root / "reports" / "relation-extraction-report.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(render_report(result), encoding="utf-8")
    print(f"关系提取报告已生成：{output.relative_to(root)}")
    print(f"候选关系：{len(result.candidate_relations)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
