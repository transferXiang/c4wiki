from __future__ import annotations

from pathlib import Path

try:
    from .common import Asset, load_assets, load_reviewed_relations, project_root_from_script, quote_c4, variable_name
except ImportError:
    from common import Asset, load_assets, load_reviewed_relations, project_root_from_script, quote_c4, variable_name  # type: ignore


RELATION_LABELS = {
    "uses": "使用",
    "depends_on": "依赖",
    "supports": "支撑",
    "extends": "扩展",
}

VIEW_DEFINITIONS = [
    (
        "proactive_service_view",
        "主动服务链路视图",
        [
            "dfs.bm_proactive_service.*",
            "dfs.bm_intelligent_self_service.fp_self_diagnosis",
            "dfs.bm_intelligent_self_service.fp_xiaoyi_entry",
        ],
    ),
    (
        "self_service_view",
        "智能自服务视图",
        [
            "dfs.bm_intelligent_self_service.*",
            "dfs.cd_diagnosis.*",
            "dfs.cd_log_evidence.cap_log_collection",
        ],
    ),
    (
        "remote_service_view",
        "远程协同服务视图",
        [
            "dfs.bm_remote_collaboration_service.*",
            "dfs.cd_diagnosis.cap_diagnosis_orchestration",
            "dfs.cd_log_evidence.cap_log_collection",
        ],
    ),
    (
        "onsite_service_view",
        "现场维修服务视图",
        [
            "dfs.bm_onsite_maintenance_service.*",
            "dfs.cd_diagnosis.cap_diagnosis_orchestration",
        ],
    ),
    (
        "feedback_status_view",
        "反馈闭环与服务状态视图",
        [
            "dfs.bm_feedback_status.*",
            "dfs.cd_log_evidence.cap_log_collection",
            "dfs.bm_proactive_service.fp_progress_notification",
        ],
    ),
    (
        "platform_ecosystem_view",
        "平台与生态开放视图",
        [
            "dfs.bm_platform_ecosystem.*",
            "dfs.bm_proactive_service.fp_cross_device_proactive_service",
            "dfs.cd_diagnosis.*",
            "dfs.cd_log_evidence.*",
        ],
    ),
    (
        "diagnosis_capability_view",
        "诊断能力关系视图",
        [
            "dfs.cd_diagnosis.*",
            "dfs.bm_intelligent_self_service.fp_xiaoyi_entry",
            "dfs.bm_intelligent_self_service.fp_self_diagnosis",
            "dfs.bm_intelligent_self_service.fp_scenario_solution",
            "dfs.bm_remote_collaboration_service.fp_remote_diagnosis_repair",
            "dfs.bm_onsite_maintenance_service.fp_service_center_diagnosis",
            "dfs.bm_platform_ecosystem.fp_unified_diagnosis_platform",
            "dfs.bm_platform_ecosystem.fp_diagnosis_template_management",
        ],
    ),
    (
        "log_evidence_view",
        "日志证据闭环视图",
        [
            "dfs.cd_log_evidence.*",
            "dfs.bm_remote_collaboration_service.fp_remote_log",
            "dfs.bm_remote_collaboration_service.fp_remote_diagnosis_repair",
            "dfs.bm_intelligent_self_service.fp_feedback",
            "dfs.bm_feedback_status.fp_user_feedback_loop",
            "dfs.bm_feedback_status.fp_log_evidence_loop",
            "dfs.bm_platform_ecosystem.fp_log_task_management",
        ],
    ),
    (
        "service_entry_interaction_capability_view",
        "服务入口与智能交互能力域视图",
        [
            "dfs.cd_service_entry_interaction.*",
            "dfs.bm_intelligent_self_service.fp_xiaoyi_entry",
            "dfs.bm_intelligent_self_service.fp_help_service",
            "dfs.bm_intelligent_self_service.fp_customer_service_xiaoyi",
            "dfs.bm_platform_ecosystem.fp_third_party_xiaoyi_entry",
        ],
    ),
    (
        "proactive_touch_capability_view",
        "主动感知与智能触达能力域视图",
        [
            "dfs.cd_proactive_touch.*",
            "dfs.bm_proactive_service.*",
        ],
    ),
    (
        "repair_closure_capability_view",
        "修复执行与结果闭环能力域视图",
        [
            "dfs.cd_repair_closure.*",
            "dfs.bm_intelligent_self_service.fp_self_diagnosis",
            "dfs.bm_proactive_service.fp_detection_repair_guidance",
            "dfs.bm_remote_collaboration_service.fp_remote_diagnosis_repair",
            "dfs.bm_onsite_maintenance_service.fp_service_center_diagnosis",
        ],
    ),
    (
        "remote_collaboration_capability_view",
        "远程协同服务能力域视图",
        [
            "dfs.cd_remote_collaboration.*",
            "dfs.bm_remote_collaboration_service.*",
        ],
    ),
    (
        "onsite_trusted_repair_capability_view",
        "现场维修与可信维修能力域视图",
        [
            "dfs.cd_onsite_trusted_repair.*",
            "dfs.bm_onsite_maintenance_service.*",
        ],
    ),
    (
        "status_feedback_capability_view",
        "状态可见与反馈闭环能力域视图",
        [
            "dfs.cd_status_feedback.*",
            "dfs.bm_feedback_status.*",
            "dfs.bm_proactive_service.fp_progress_notification",
            "dfs.bm_intelligent_self_service.fp_feedback",
        ],
    ),
    (
        "multi_device_plus8_capability_view",
        "多设备与 +8 能力复用能力域视图",
        [
            "dfs.cd_multi_device_plus8.*",
            "dfs.bm_platform_ecosystem.fp_plus8_capability_reuse",
            "dfs.bm_proactive_service.fp_cross_device_proactive_service",
            "dfs.bm_remote_collaboration_service.fp_multi_device_remote_collaboration",
            "dfs.bm_remote_collaboration_service.fp_multi_device_screen_sharing",
            "dfs.bm_onsite_maintenance_service.fp_pc_wearable_tap_connect",
        ],
    ),
    (
        "ecosystem_trusted_service_capability_view",
        "生态开放与服务可信能力域视图",
        [
            "dfs.cd_ecosystem_trusted_service.*",
            "dfs.bm_platform_ecosystem.fp_third_party_service_info_open",
            "dfs.bm_platform_ecosystem.fp_third_party_xiaoyi_entry",
            "dfs.bm_platform_ecosystem.fp_third_party_diagnosis_access",
            "dfs.bm_feedback_status.fp_repair_status_query",
            "dfs.bm_feedback_status.fp_parts_authenticity_query",
        ],
    ),
    (
        "platform_engineering_governance_capability_view",
        "平台工程与能力治理能力域视图",
        [
            "dfs.cd_platform_engineering_governance.*",
            "dfs.bm_platform_ecosystem.fp_capability_asset_management",
            "dfs.bm_platform_ecosystem.fp_asset_as_code_governance",
            "dfs.bm_platform_ecosystem.fp_unified_diagnosis_platform",
            "dfs.bm_platform_ecosystem.fp_diagnosis_template_management",
            "dfs.bm_platform_ecosystem.fp_intelligent_operations_platform",
        ],
    ),
    (
        "service_journey_view",
        "用户问题服务闭环主链路视图",
        [
            "dfs.bm_proactive_service.*",
            "dfs.bm_intelligent_self_service.*",
            "dfs.bm_remote_collaboration_service.*",
            "dfs.bm_onsite_maintenance_service.*",
            "dfs.bm_feedback_status.*",
            "dfs.cd_service_entry_interaction.*",
            "dfs.cd_proactive_touch.*",
            "dfs.cd_diagnosis.*",
            "dfs.cd_log_evidence.*",
            "dfs.cd_repair_closure.*",
            "dfs.cd_remote_collaboration.*",
            "dfs.cd_onsite_trusted_repair.*",
            "dfs.cd_status_feedback.*",
            "dfs.cd_multi_device_plus8.*",
            "dfs.cd_ecosystem_trusted_service.*",
            "dfs.cd_platform_engineering_governance.*",
        ],
    ),
]


def _asset_line(asset: Asset, indent: int) -> list[str]:
    spaces = " " * indent
    element = "domain" if asset.type in {"business_module", "capability_domain"} else "capability"
    return [
        f"{spaces}{variable_name(asset.id)} = {element} '{quote_c4(asset.name)}' {{",
        f"{spaces}  style {{",
        f"{spaces}  }}",
        f"{spaces}}}",
    ]


def _asset_block(asset: Asset, children: list[Asset], indent: int) -> list[str]:
    spaces = " " * indent
    element = "domain" if asset.type in {"business_module", "capability_domain"} else "capability"
    lines = [
        f"{spaces}{variable_name(asset.id)} = {element} '{quote_c4(asset.name)}' {{",
        f"{spaces}  style {{",
        f"{spaces}  }}",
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


def generate_likec4(root: Path) -> str:
    assets, errors = load_assets(root)
    if errors:
        raise ValueError("\n".join(errors))

    assets_by_id = {asset.id: asset for asset in assets}
    relations = load_reviewed_relations(root)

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
        "specification {",
        "  element actor",
        "  element system",
        "  element domain",
        "  element capability",
        "}",
        "",
        "model {",
        "  user = actor '终端用户' {",
        "    style {",
        "    }",
        "  }",
        "",
        "  dfs = system 'DFS 数字化服务体系' {",
        "    style {",
        "    }",
    ]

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

    lines.extend(["}", "", "views {", "  view index {", "    title 'DFS 能力资产全景图'", "    include *", "  }"])

    for view_id, title, includes in VIEW_DEFINITIONS:
        lines.extend(["", f"  view {view_id} {{", f"    title '{quote_c4(title)}'"])
        for include in includes:
            lines.append(f"    include {include}")
        lines.append("  }")

    lines.extend(["}", ""])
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
