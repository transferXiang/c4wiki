from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml


ASSET_TYPES = {"actor", "business_module", "function_point", "capability_domain", "capability"}
ASSET_STATUSES = {"active", "planned", "deprecated"}
RELATION_TYPES = {"contains", "belongs_to", "uses", "depends_on", "supports", "extends", "operates", "maintains"}
ID_PATTERN = re.compile(r"^[a-z][a-z0-9-]*$")


@dataclass(frozen=True)
class Asset:
    id: str
    type: str
    name: str
    status: str
    description: str
    path: Path
    metadata: dict[str, Any]
    body: str


def project_root_from_script() -> Path:
    return Path(__file__).resolve().parents[1]


def parse_markdown_asset(path: Path) -> Asset:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        raise ValueError(f"{path} 缺少 YAML Frontmatter")

    parts = text.split("---\n", 2)
    if len(parts) < 3:
        raise ValueError(f"{path} 的 YAML Frontmatter 未闭合")

    metadata = yaml.safe_load(parts[1]) or {}
    if not isinstance(metadata, dict):
        raise ValueError(f"{path} 的 YAML Frontmatter 必须是对象")

    return Asset(
        id=str(metadata.get("id", "")),
        type=str(metadata.get("type", "")),
        name=str(metadata.get("name", "")),
        status=str(metadata.get("status", "")),
        description=str(metadata.get("description", "")),
        path=path,
        metadata=metadata,
        body=parts[2].strip(),
    )


def load_assets(root: Path) -> tuple[list[Asset], list[str]]:
    assets: list[Asset] = []
    errors: list[str] = []
    assets_root = root / "assets"

    for path in sorted(assets_root.glob("**/*.md")):
        if path.name.startswith("_"):
            continue
        try:
            assets.append(parse_markdown_asset(path))
        except Exception as exc:  # noqa: BLE001
            errors.append(str(exc))

    return assets, errors


def load_yaml_file(path: Path, default: dict[str, Any]) -> dict[str, Any]:
    if not path.exists():
        return default

    data = yaml.safe_load(path.read_text(encoding="utf-8")) or default
    if not isinstance(data, dict):
        raise ValueError(f"{path} 必须是 YAML 对象")
    return data


def load_reviewed_relations(root: Path) -> list[dict[str, Any]]:
    data = load_yaml_file(root / "relations" / "reviewed-relations.yaml", {"relations": []})
    relations = data.get("relations", [])
    if not isinstance(relations, list):
        raise ValueError("relations/reviewed-relations.yaml 中的 relations 必须是列表")
    return relations


def load_derived_relations(root: Path) -> list[dict[str, Any]]:
    data = load_yaml_file(root / "relations" / "derived-relations.yaml", {"derived_relations": []})
    relations = data.get("derived_relations", [])
    if not isinstance(relations, list):
        raise ValueError("relations/derived-relations.yaml 中的 derived_relations 必须是列表")
    return relations


def load_model_relations(root: Path) -> list[dict[str, Any]]:
    return load_reviewed_relations(root) + load_derived_relations(root)


def load_views(root: Path) -> list[dict[str, Any]]:
    data = load_yaml_file(root / "relations" / "views.yaml", {"views": []})
    views = data.get("views", [])
    if not isinstance(views, list):
        raise ValueError("relations/views.yaml 中的 views 必须是列表")
    return views


def variable_name(asset_id: str) -> str:
    name = asset_id.replace("-", "_")
    if name and name[0].isdigit():
        return f"asset_{name}"
    return name


def quote_c4(value: str) -> str:
    return str(value).replace("\\", "\\\\").replace("'", "\\'")
