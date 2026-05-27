from __future__ import annotations

from pathlib import Path

try:
    from .common import Asset, load_assets, load_model_relations, load_views, project_root_from_script, quote_c4, variable_name
except ImportError:
    from common import Asset, load_assets, load_model_relations, load_views, project_root_from_script, quote_c4, variable_name  # type: ignore


RELATION_LABELS = {
    "uses": "使用",
    "depends_on": "依赖",
    "supports": "支撑",
    "extends": "扩展",
    "operates": "操作",
    "maintains": "维护",
}

# 每种资产类型映射到独立的 element kind，各带不同形状和颜色
KIND_CONFIG = {
    "actor": {
        "kind": "actor",
        "label": "角色",
        "shape": "person",
        "color": "gray",
    },
    "business_module": {
        "kind": "business_module",
        "label": "业务模块",
        "shape": "cylinder",
        "color": "blue",
    },
    "function_point": {
        "kind": "function_point",
        "label": "功能点",
        "shape": "rectangle",
        "color": "sky",
    },
    "capability_domain": {
        "kind": "capability_domain",
        "label": "能力域",
        "shape": "cylinder",
        "color": "indigo",
    },
    "capability": {
        "kind": "capability",
        "label": "能力",
        "shape": "rectangle",
        "color": "green",
    },
}


def _asset_line(asset: Asset, indent: int) -> list[str]:
    spaces = " " * indent
    cfg = KIND_CONFIG.get(asset.type, {"kind": "capability"})
    return [
        f"{spaces}{variable_name(asset.id)} = {cfg['kind']} '{quote_c4(asset.name)}' {{",
        f"{spaces}}}",
    ]


def _asset_block(asset: Asset, children: list[Asset], indent: int) -> list[str]:
    spaces = " " * indent
    cfg = KIND_CONFIG.get(asset.type, {"kind": "capability"})
    lines = [f"{spaces}{variable_name(asset.id)} = {cfg['kind']} '{quote_c4(asset.name)}' {{"]
    for child in children:
        lines.append("")
        lines.extend(_asset_line(child, indent + 2))
    lines.append(f"{spaces}}}")
    return lines


def _path_for(asset: Asset, assets_by_id: dict[str, Asset]) -> str:
    var = variable_name(asset.id)
    if asset.type == "actor":
        return var
    if asset.type == "function_point":
        parent_id = str(asset.metadata.get("business_module", "")).strip()
        if parent_id in assets_by_id:
            return f"dfs.{variable_name(parent_id)}.{var}"
    if asset.type == "capability":
        parent_id = str(asset.metadata.get("capability_domain", "")).strip()
        if parent_id in assets_by_id:
            return f"dfs.{variable_name(parent_id)}.{var}"
    return f"dfs.{var}"


def _generate_specification() -> list[str]:
    """每种资产类型独立一个 element kind，带默认形状和颜色"""
    lines = [
        "specification {",
        "  element actor {",
        "    style {",
        "      shape person",
        "      color gray",
        "    }",
        "  }",
        "  element system {",
        "    style {",
        "      color slate",
        "    }",
        "  }",
    ]
    for atype in ["business_module", "function_point", "capability_domain", "capability"]:
        cfg = KIND_CONFIG[atype]
        lines.append(f"  element {cfg['kind']} {{")
        lines.append("    style {")
        lines.append(f"      shape {cfg['shape']}")
        lines.append(f"      color {cfg['color']}")
        lines.append("    }")
        lines.append("  }")
    lines.extend(["}", ""])
    return lines


def _generate_model(assets: list[Asset], relations: list[dict]) -> list[str]:
    assets_by_id = {asset.id: asset for asset in assets}

    actors = sorted((a for a in assets if a.type == "actor"), key=lambda a: a.id)
    business_modules = sorted((a for a in assets if a.type == "business_module"), key=lambda a: a.id)
    capability_domains = sorted((a for a in assets if a.type == "capability_domain"), key=lambda a: a.id)
    capabilities = sorted((a for a in assets if a.type == "capability"), key=lambda a: a.id)

    fps_by_bm: dict[str, list[Asset]] = {asset.id: [] for asset in business_modules}
    for asset in (a for a in assets if a.type == "function_point"):
        fps_by_bm.setdefault(str(asset.metadata.get("business_module", "")), []).append(asset)

    caps_by_cd: dict[str, list[Asset]] = {asset.id: [] for asset in capability_domains}
    for asset in capabilities:
        caps_by_cd.setdefault(str(asset.metadata.get("capability_domain", "")), []).append(asset)

    lines = ["model {"]
    for actor in actors:
        lines.extend(_asset_line(actor, 2))
        lines.append("")
    if lines[-1] == "":
        lines.pop()

    lines.extend(["", "  dfs = system 'DFS 数字化服务体系' {"])

    for asset in business_modules:
        lines.append("")
        lines.extend(_asset_block(asset, fps_by_bm.get(asset.id, []), 4))

    for asset in capability_domains:
        lines.append("")
        lines.extend(_asset_block(asset, caps_by_cd.get(asset.id, []), 4))

    lines.extend(["  }", ""])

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
        groups = vd.get("groups", []) or []

        if extends:
            lines.extend(["", f"  view {view_id} extends {extends} {{"])
        else:
            lines.extend(["", f"  view {view_id} {{"])
        lines.append(f"    title '{quote_c4(title)}'")
        for inc in includes:
            lines.append(f"    include {inc}")
        for group in groups:
            group_title = str(group.get("title", "")).strip()
            group_includes = group.get("includes", []) or []
            group_excludes = group.get("excludes", []) or []
            if not group_title:
                continue
            lines.append(f"    group '{quote_c4(group_title)}' {{")
            for inc in group_includes:
                lines.append(f"      include {inc}")
            for exc in group_excludes:
                lines.append(f"      exclude {exc}")
            lines.append("    }")
        for exc in excludes:
            lines.append(f"    exclude {exc}")
        lines.append("  }")

    lines.extend(["}", ""])
    return lines


def generate_likec4(root: Path) -> str:
    assets, errors = load_assets(root)
    if errors:
        raise ValueError("\n".join(errors))

    relations = load_model_relations(root)
    views = load_views(root)

    lines = _generate_specification()
    lines.extend(_generate_model(assets, relations))
    lines.extend(_generate_views(views))
    return "\n".join(lines)


def _relation_file_name(relation: dict, assets_by_id: dict[str, Asset]) -> str:
    source = assets_by_id.get(str(relation.get("source", "")).strip())
    target = assets_by_id.get(str(relation.get("target", "")).strip())
    relation_type = str(relation.get("type", "")).strip()
    if not source or not target:
        return "dfs-capability-landscape.c4"
    if source.type == "actor" and target.type == "function_point":
        return "actors-function-points.c4"
    if source.type == "business_module" and target.type == "function_point":
        return "business-modules.c4"
    if source.type == "function_point":
        return "function-points.c4"
    if source.type == "capability" and target.type == "capability_domain":
        return "capability-domains.c4"
    if source.type == "capability" and target.type == "capability":
        return "capability-dependencies.c4"
    if relation_type in {"uses", "supports", "depends_on"}:
        return "function-points.c4"
    return "dfs-capability-landscape.c4"


def _generate_likec4_with_relations(root: Path, relations: list[dict]) -> str:
    assets, errors = load_assets(root)
    if errors:
        raise ValueError("\n".join(errors))
    lines = _generate_specification()
    lines.extend(_generate_model(assets, relations))
    lines.extend(_generate_views([]))
    return "\n".join(lines)


def generate_likec4_files(root: Path) -> dict[str, str]:
    assets, errors = load_assets(root)
    if errors:
        raise ValueError("\n".join(errors))
    assets_by_id = {asset.id: asset for asset in assets}
    relations = load_model_relations(root)
    outputs = {"dfs-capability-landscape.c4": generate_likec4(root)}

    file_names = [
        "actors-function-points.c4",
        "business-modules.c4",
        "function-points.c4",
        "capability-domains.c4",
        "capability-dependencies.c4",
    ]
    for file_name in file_names:
        scoped_relations = [relation for relation in relations if _relation_file_name(relation, assets_by_id) == file_name]
        outputs[file_name] = _generate_likec4_with_relations(root, scoped_relations)
    return outputs


def write_likec4_files(root: Path) -> list[Path]:
    output_dir = root / "likec4"
    slices_dir = output_dir / "slices"
    output_dir.mkdir(parents=True, exist_ok=True)
    slices_dir.mkdir(parents=True, exist_ok=True)

    outputs = generate_likec4_files(root)
    written: list[Path] = []
    main_file = "dfs-capability-landscape.c4"
    for file_name, output in outputs.items():
        if file_name == main_file:
            output_path = output_dir / file_name
        else:
            stale_root_split = output_dir / file_name
            if stale_root_split.exists():
                stale_root_split.unlink()
            stale_nested_split = slices_dir / file_name
            if stale_nested_split.exists():
                stale_nested_split.unlink()
            output_path = slices_dir / f"{file_name}.txt"
        output_path.write_text(output, encoding="utf-8")
        written.append(output_path)
    return written


def main() -> int:
    root = project_root_from_script()
    for output_path in write_likec4_files(root):
        print(f"已生成：{output_path.relative_to(root)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
