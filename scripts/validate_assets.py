from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    from .common import (
        ASSET_STATUSES,
        ASSET_TYPES,
        ID_PATTERN,
        RELATION_TYPES,
        Asset,
        load_assets,
        load_reviewed_relations,
        project_root_from_script,
    )
except ImportError:
    from common import (  # type: ignore
        ASSET_STATUSES,
        ASSET_TYPES,
        ID_PATTERN,
        RELATION_TYPES,
        Asset,
        load_assets,
        load_reviewed_relations,
        project_root_from_script,
    )


@dataclass
class ValidationResult:
    asset_count: int = 0
    relation_count: int = 0
    type_counts: dict[str, int] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    @property
    def ok(self) -> bool:
        return not self.errors


def _require(asset: Asset, field_name: str, result: ValidationResult) -> None:
    if not str(asset.metadata.get(field_name, "")).strip():
        result.errors.append(f"{asset.path.name} 缺少必填字段: {field_name}")


def _validate_asset(asset: Asset, assets_by_id: dict[str, Asset], result: ValidationResult) -> None:
    for field_name in ("id", "type", "name", "status", "description"):
        _require(asset, field_name, result)

    if asset.id and not ID_PATTERN.match(asset.id):
        result.errors.append(f"{asset.id} 的 id 只能包含小写英文、数字和短横线，并且必须以英文开头")

    if asset.type and asset.type not in ASSET_TYPES:
        result.errors.append(f"{asset.id} 的 type 非法: {asset.type}")

    if asset.status and asset.status not in ASSET_STATUSES:
        result.errors.append(f"{asset.id} 的 status 非法: {asset.status}")

    if asset.type == "function_point":
        business_module = str(asset.metadata.get("business_module", "")).strip()
        if not business_module:
            result.errors.append(f"{asset.id} 缺少 business_module 字段")
        elif business_module not in assets_by_id or assets_by_id[business_module].type != "business_module":
            result.errors.append(f"{asset.id} 的 business_module 指向不存在的 business_module: {business_module}")

    if asset.type == "capability":
        capability_domain = str(asset.metadata.get("capability_domain", "")).strip()
        if not capability_domain:
            result.errors.append(f"{asset.id} 缺少 capability_domain 字段")
        elif capability_domain not in assets_by_id or assets_by_id[capability_domain].type != "capability_domain":
            result.errors.append(f"{asset.id} 的 capability_domain 指向不存在的 capability_domain: {capability_domain}")
        if not str(asset.metadata.get("maturity", "")).strip():
            result.warnings.append(f"{asset.id} 缺少 maturity 字段")


def _validate_relation(
    relation: dict[str, Any],
    index: int,
    assets_by_id: dict[str, Asset],
    seen_edges: set[tuple[str, str, str]],
    result: ValidationResult,
) -> None:
    relation_id = str(relation.get("id", f"第 {index} 条关系"))
    source = str(relation.get("source", "")).strip()
    target = str(relation.get("target", "")).strip()
    relation_type = str(relation.get("type", "")).strip()

    for field_name in ("id", "source", "target", "type", "description"):
        if not str(relation.get(field_name, "")).strip():
            result.errors.append(f"{relation_id} 缺少必填字段: {field_name}")

    if source and source not in assets_by_id:
        result.errors.append(f"{relation_id} 的 source 不存在: {source}")

    if target and target not in assets_by_id:
        result.errors.append(f"{relation_id} 的 target 不存在: {target}")

    if relation_type and relation_type not in RELATION_TYPES:
        result.errors.append(f"{relation_id} 的 type 非法: {relation_type}")

    edge = (source, target, relation_type)
    if edge in seen_edges:
        result.warnings.append(f"{relation_id} 是重复关系: {source} -> {target} ({relation_type})")
    seen_edges.add(edge)


def validate_project(root: Path) -> ValidationResult:
    result = ValidationResult()
    assets, parse_errors = load_assets(root)
    result.errors.extend(parse_errors)
    result.asset_count = len(assets)

    assets_by_id: dict[str, Asset] = {}
    duplicate_ids: set[str] = set()
    for asset in assets:
        if asset.id in assets_by_id:
            duplicate_ids.add(asset.id)
        else:
            assets_by_id[asset.id] = asset
        result.type_counts[asset.type] = result.type_counts.get(asset.type, 0) + 1

    for asset_id in sorted(duplicate_ids):
        result.errors.append(f"资产 id 重复: {asset_id}")

    for asset in assets:
        _validate_asset(asset, assets_by_id, result)

    try:
        relations = load_reviewed_relations(root)
    except Exception as exc:  # noqa: BLE001
        result.errors.append(str(exc))
        relations = []

    result.relation_count = len(relations)
    seen_edges: set[tuple[str, str, str]] = set()
    for index, relation in enumerate(relations, start=1):
        if not isinstance(relation, dict):
            result.errors.append(f"第 {index} 条关系必须是对象")
            continue
        _validate_relation(relation, index, assets_by_id, seen_edges, result)

    return result


def render_report(result: ValidationResult) -> str:
    lines = [
        "# DFS 能力资产质量报告",
        "",
        "## 一、基础校验结果",
        "",
        f"- 资产总数：{result.asset_count}",
        f"- 关系总数：{result.relation_count}",
    ]

    for asset_type in ("business_module", "function_point", "capability_domain", "capability"):
        lines.append(f"- {asset_type}：{result.type_counts.get(asset_type, 0)}")

    lines.extend(["", "## 二、错误", ""])
    if result.errors:
        lines.extend(f"- {error}" for error in result.errors)
    else:
        lines.append("暂无。")

    lines.extend(["", "## 三、告警", ""])
    if result.warnings:
        lines.extend(f"- {warning}" for warning in result.warnings)
    else:
        lines.append("暂无。")

    lines.extend(["", "## 四、结论", "", "通过。" if result.ok else "未通过，请先修复错误。"])
    return "\n".join(lines) + "\n"


def main() -> int:
    root = project_root_from_script()
    result = validate_project(root)
    reports_dir = root / "reports"
    reports_dir.mkdir(parents=True, exist_ok=True)
    (reports_dir / "quality-report.md").write_text(render_report(result), encoding="utf-8")

    print(f"资产：{result.asset_count}，关系：{result.relation_count}")
    print(f"错误：{len(result.errors)}，告警：{len(result.warnings)}")
    print("报告：reports/quality-report.md")
    return 0 if result.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
