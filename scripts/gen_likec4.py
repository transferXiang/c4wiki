from __future__ import annotations

from pathlib import Path

try:
    from .common import Asset, load_assets, load_reviewed_relations, load_views, project_root_from_script, quote_c4, variable_name
except ImportError:
    from common import Asset, load_assets, load_reviewed_relations, load_views, project_root_from_script, quote_c4, variable_name  # type: ignore


RELATION_LABELS = {
    "uses": "使用",
    "depends_on": "依赖",
    "supports": "支撑",
    "extends": "扩展",
}

# specification 中定义的元素样式
ELEMENT_STYLES = {
    "business_module":  {"color": "#2563EB"},  # 业务模块 - 蓝色
    "function_point":   {"color": "#DC2626"},  # 功能点 - 红色
    "capability_domain":{"color": "#7C3AED"},  # 能力域 - 紫色
    "capability":       {"color": "#059669"},  # 能力 - 绿色
    "system":           {"color": "#111827"},  # 系统 - 黑色
    "actor":            {"color": "#6B7280"},  # 用户 - 灰色
}


def _asset_line(asset: Asset, indent: int) -> list[str]:
    spaces = " " * indent
    element = "domain" if asset.type in {"business_module", "capability_domain"} else "capability"
    return [
        f"{spaces}{variable_name(asset.id)} = {element} '{quote_c4(asset.name)}' {{",
        f"{spaces}}}",
    ]


def _asset_block(asset: Asset, children: list[Asset], indent: int) -> list[str]:
    spaces = " " * indent
    element = "domain" if asset.type in {"business_module", "capability_domain"} else "capability"
    lines = [
        f"{spaces}{variable_name(asset.id)} = {element} '{quote_c4(asset.name)}' {{",
    ]
    for child in children:
        lines.append("")
        lines.extend(_asset_line(child, indent + 2))
    lines.append(f"{spaces}}}")
    return lines


def _path_for(asset: Asset, assets_by_id: dict[str, Asset]) -> str:
    var = variable_name(asset.id)
    if asset.type == "function_point":
        parent_id = str(asset.metadata.get("business_module", "")).strip()
        if parent_id in assets_by_id:
            return f"dfs.{variable_name(parent_id)}.{var}"
    if asset.type == "capability":
        parent_id = str(asset.metadata.get("capability_domain", "")).strip()
        if parent_id in assets_by_id:
            return f"dfs.{variable_name(parent_id)}.{var}"
    return f"dfs.{var}"


def _generate_model(assets: list[Asset], relations: list[dict]) -> list[str]:
    """生成 model 块"""
    assets_by_id = {asset.id: asset for asset in assets}

    business_modules = sorted((a for a in assets if a.type == "business_module"), key=lambda a: a.id)
    function_points = sorted((a for a in assets if a.type == "function_point"), key=lambda a: a.id)
    capability_domains = sorted((a for a in assets if a.type == "capability_domain"), key=lambda a: a.id)
    capabilities = sorted((a for a in assets if a.type == "capability"), key=lambda a: a.id)

    fps_by_bm: dict[str, list[Asset]] = {asset.id: [] for asset in business_modules}
    for asset in function_points:
        fps_by_bm.setdefault(str(asset.metadata.get("business_module", "")), []).append(asset)

    caps_by_cd: dict[str, list[Asset]] = {asset.id: [] for asset in capability_domains}
    for asset in capabilities:
        caps_by_cd.setdefault(str(asset.metadata.get("capability_domain", "")), []).append(asset)

    lines = [
        "model {",
        "  user = actor '终端用户' {",
        "  }",
        "",
        "  dfs = system 'DFS 数字化服务体系' {",
    ]

    for asset in business_modules:
        lines.append("")
        lines.extend(_asset_block(asset, fps_by_bm.get(asset.id, []), 4))

    for asset in capability_domains:
        lines.append("")
        lines.extend(_asset_block(asset, caps_by_cd.get(asset.id, []), 4))

    lines.extend(["  }", ""])

    # 关系
    for relation in relations:
        relation_type = relation.get("type")
        if relation_type in {"contains", "belongs_to"}:
            continue
        source_id = str(relation.get("source", "")).strip()
        target_id = str(relation.get("target", "")).strip()
        if source_id not in assets_by_id or target_id not in assets_by_id:
            continue
        label = RELATION_LABELS.get(str(relation_type), str(relation_type))
        source_path = _path_for(assets_by_id[source_id], assets_by_id)
        target_path = _path_for(assets_by_id[target_id], assets_by_id)
        lines.append(f"  {source_path} -> {target_path} '{quote_c4(label)}'")

    lines.extend(["}", ""])
    return lines


def _generate_views(view_definitions: list[dict]) -> list[str]:
    """从 views.yaml 定义生成 views 块"""
    lines = [
        "views {",
        "  view index {",
        "    title 'DFS 能力资产全景图'",
        "    include *",
        "  }",
    ]

    for vd in view_definitions:
        view_id = str(vd.get("id", "")).strip()
        title = str(vd.get("title", "")).strip()
        extends = str(vd.get("extends", "")).strip()
        includes = vd.get("includes", []) or []
        excludes = vd.get("excludes", []) or []

        if extends:
            lines.extend(["", f"  view {view_id} extends {extends} {{"])
        else:
            lines.extend(["", f"  view {view_id} {{"])
        lines.append(f"    title '{quote_c4(title)}'")
        for inc in includes:
            lines.append(f"    include {inc}")
        for exc in excludes:
            lines.append(f"    exclude {exc}")
        lines.append("  }")

    lines.extend(["}", ""])
    return lines


def generate_likec4(root: Path) -> str:
    assets, errors = load_assets(root)
    if errors:
        raise ValueError("\n".join(errors))

    relations = load_reviewed_relations(root)
    views = load_views(root)

    lines = [
        "specification {",
        "  element actor",
        "  element system",
        "  element domain",
        "  element capability",
        "}",
        "",
    ]
    lines.extend(_generate_model(assets, relations))
    lines.extend(_generate_views(views))
    return "\n".join(lines)


def main() -> int:
    root = project_root_from_script()
    output = generate_likec4(root)
    output_path = root / "likec4" / "dfs-capability-landscape.c4"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(output, encoding="utf-8")
    print(f"已生成：{output_path.relative_to(root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
