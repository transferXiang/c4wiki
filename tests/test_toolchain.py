import tempfile
import textwrap
import unittest
from pathlib import Path

from scripts import gen_likec4, validate_assets


def write_file(root: Path, relative_path: str, content: str) -> None:
    path = root / relative_path
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(textwrap.dedent(content).strip() + "\n", encoding="utf-8")


def write_valid_project(root: Path) -> None:
    write_file(
        root,
        "assets/business-modules/自服务.md",
        """
        ---
        id: bm-self-service
        type: business_module
        name: 自服务
        status: active
        description: 面向终端用户的自助服务入口。
        ---

        # 自服务
        """,
    )
    write_file(
        root,
        "assets/function-points/有问题找小艺.md",
        """
        ---
        id: fp-xiaoyi-entry
        type: function_point
        name: 有问题找小艺
        status: active
        business_module: bm-self-service
        description: 用户通过小艺发起问题求助。
        ---

        # 有问题找小艺
        """,
    )
    write_file(
        root,
        "assets/capability-domains/诊断能力域.md",
        """
        ---
        id: cd-diagnosis
        type: capability_domain
        name: 诊断能力域
        status: active
        description: 承载诊断编排和故障分析能力。
        ---

        # 诊断能力域
        """,
    )
    write_file(
        root,
        "assets/capabilities/诊断编排与执行能力.md",
        """
        ---
        id: cap-diagnosis-orchestration
        type: capability
        name: 诊断编排与执行能力
        status: active
        capability_domain: cd-diagnosis
        maturity: L2
        description: 基于规则和模板执行诊断流程。
        ---

        # 诊断编排与执行能力
        """,
    )
    write_file(
        root,
        "relations/reviewed-relations.yaml",
        """
        relations:
          - id: rel-001
            source: bm-self-service
            target: fp-xiaoyi-entry
            type: contains
            confidence: 1.0
            source_type: human
            description: 自服务包含有问题找小艺。
          - id: rel-002
            source: fp-xiaoyi-entry
            target: cap-diagnosis-orchestration
            type: uses
            confidence: 1.0
            source_type: human
            description: 有问题找小艺使用诊断编排能力。
          - id: rel-003
            source: cap-diagnosis-orchestration
            target: cd-diagnosis
            type: belongs_to
            confidence: 1.0
            source_type: human
            description: 诊断编排能力归属诊断能力域。
        """,
    )


class ToolchainTest(unittest.TestCase):
    def test_validate_project_reports_no_errors_for_valid_assets(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_valid_project(root)

            result = validate_assets.validate_project(root)

            self.assertEqual([], result.errors)
            self.assertEqual(4, result.asset_count)
            self.assertEqual(3, result.relation_count)

    def test_validate_project_reports_broken_frontmatter_reference(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_valid_project(root)
            write_file(
                root,
                "assets/function-points/断裂功能点.md",
                """
                ---
                id: fp-broken
                type: function_point
                name: 断裂功能点
                status: active
                business_module: bm-missing
                description: 指向不存在业务模块的功能点。
                ---

                # 断裂功能点
                """,
            )

            result = validate_assets.validate_project(root)

            self.assertIn("fp-broken 的 business_module 指向不存在的 business_module: bm-missing", result.errors)

    def test_likec4_generation_contains_assets_and_reviewed_relation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_valid_project(root)

            output = gen_likec4.generate_likec4(root)

            self.assertIn("bm_self_service = domain '自服务'", output)
            self.assertIn("fp_xiaoyi_entry = capability '有问题找小艺'", output)
            self.assertIn("cap_diagnosis_orchestration = capability '诊断编排与执行能力'", output)
            self.assertIn("dfs.bm_self_service.fp_xiaoyi_entry -> dfs.cd_diagnosis.cap_diagnosis_orchestration '使用'", output)

    def test_likec4_generation_omits_node_descriptions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            write_valid_project(root)

            output = gen_likec4.generate_likec4(root)

            self.assertNotIn("description '", output)

    def test_repository_likec4_contains_scene_views_and_key_relations(self):
        root = Path(__file__).resolve().parents[1]

        output = gen_likec4.generate_likec4(root)

        expected_views = {
            "proactive_service_view": "主动服务链路视图",
            "self_service_view": "智能自服务视图",
            "remote_service_view": "远程协同服务视图",
            "onsite_service_view": "现场维修服务视图",
            "feedback_status_view": "反馈闭环与服务状态视图",
            "platform_ecosystem_view": "平台与生态开放视图",
            "diagnosis_capability_view": "诊断能力关系视图",
            "log_evidence_view": "日志证据闭环视图",
            "service_entry_interaction_capability_view": "服务入口与智能交互能力域视图",
            "proactive_touch_capability_view": "主动感知与智能触达能力域视图",
            "repair_closure_capability_view": "修复执行与结果闭环能力域视图",
            "remote_collaboration_capability_view": "远程协同服务能力域视图",
            "onsite_trusted_repair_capability_view": "现场维修与可信维修能力域视图",
            "status_feedback_capability_view": "状态可见与反馈闭环能力域视图",
            "multi_device_plus8_capability_view": "多设备与 +8 能力复用能力域视图",
            "ecosystem_trusted_service_capability_view": "生态开放与服务可信能力域视图",
            "platform_engineering_governance_capability_view": "平台工程与能力治理能力域视图",
            "service_journey_view": "用户问题服务闭环主链路视图",
        }
        for view_id, title in expected_views.items():
            self.assertIn(f"view {view_id}", output)
            self.assertIn(f"title '{title}'", output)

        self.assertIn(
            "dfs.bm_proactive_service.fp_smart_reminder -> dfs.bm_proactive_service.fp_detection_repair_guidance '使用'",
            output,
        )
        self.assertIn(
            "dfs.bm_remote_collaboration_service.fp_sms_one_click_start -> dfs.bm_remote_collaboration_service.fp_remote_desktop '支撑'",
            output,
        )
        self.assertIn(
            "dfs.bm_platform_ecosystem.fp_plus8_capability_reuse -> dfs.bm_proactive_service.fp_cross_device_proactive_service '依赖'",
            output,
        )

    def test_repository_assets_cover_six_business_scene_groups(self):
        root = Path(__file__).resolve().parents[1]

        result = validate_assets.validate_project(root)
        assets, _ = validate_assets.load_assets(root)
        assets_by_id = {asset.id: asset for asset in assets}

        expected_business_modules = {
            "bm-proactive-service": "主动服务场景",
            "bm-intelligent-self-service": "智能自服务场景",
            "bm-remote-collaboration-service": "远程协同服务场景",
            "bm-onsite-maintenance-service": "现场维修服务场景",
            "bm-feedback-status": "反馈闭环与服务状态场景",
            "bm-platform-ecosystem": "平台与生态开放场景",
        }
        expected_function_points = {
            "fp-smart-reminder",
            "fp-cloud-precision-push",
            "fp-public-opinion-risk-warning",
            "fp-cross-device-proactive-service",
            "fp-progress-notification",
            "fp-xiaoyi-entry",
            "fp-customer-service-xiaoyi",
            "fp-self-diagnosis",
            "fp-help-service",
            "fp-feedback",
            "fp-remote-diagnosis-repair",
            "fp-remote-log",
            "fp-remote-desktop",
            "fp-multi-device-remote-collaboration",
            "fp-multi-device-screen-sharing",
            "fp-remote-service-continuity",
            "fp-service-center-diagnosis",
            "fp-one-click-upgrade",
            "fp-refurbish-code",
            "fp-maintenance-mode",
            "fp-passwordless-maintenance",
            "fp-data-protection",
            "fp-offline-data-recovery",
            "fp-ssd-mainboard-plug-and-play",
            "fp-offline-boot-diagnosis",
            "fp-service-tool-harmonyos",
            "fp-pc-wearable-tap-connect",
            "fp-user-feedback-loop",
            "fp-service-status-visible",
            "fp-log-evidence-loop",
            "fp-repair-status-query",
            "fp-parts-authenticity-query",
            "fp-phone-follow-up-satisfaction",
            "fp-unified-diagnosis-platform",
            "fp-diagnosis-template-management",
            "fp-capability-asset-management",
            "fp-asset-as-code-governance",
            "fp-log-task-management",
            "fp-intelligent-operations-platform",
            "fp-third-party-service-info-open",
            "fp-third-party-xiaoyi-entry",
            "fp-third-party-diagnosis-access",
            "fp-plus8-capability-reuse",
            "fp-detection-repair-guidance",
            "fp-scenario-solution",
            "fp-sms-one-click-start",
        }
        expected_capability_domains = {
            "cd-service-entry-interaction": "服务入口与智能交互能力域",
            "cd-proactive-touch": "主动感知与智能触达能力域",
            "cd-diagnosis": "诊断编排与故障定位能力域",
            "cd-log-evidence": "日志采集与证据链能力域",
            "cd-repair-closure": "修复执行与结果闭环能力域",
            "cd-remote-collaboration": "远程协同服务能力域",
            "cd-onsite-trusted-repair": "现场维修与可信维修能力域",
            "cd-status-feedback": "状态可见与反馈闭环能力域",
            "cd-multi-device-plus8": "多设备与 +8 能力复用能力域",
            "cd-ecosystem-trusted-service": "生态开放与服务可信能力域",
            "cd-platform-engineering-governance": "平台工程与能力治理能力域",
        }

        self.assertEqual([], result.errors)
        for asset_id, name in expected_business_modules.items():
            self.assertIn(asset_id, assets_by_id)
            self.assertEqual("business_module", assets_by_id[asset_id].type)
            self.assertEqual(name, assets_by_id[asset_id].name)

        for asset_id in expected_function_points:
            self.assertIn(asset_id, assets_by_id)
            self.assertEqual("function_point", assets_by_id[asset_id].type)
            self.assertIn(assets_by_id[asset_id].metadata["business_module"], expected_business_modules)

        for asset_id, name in expected_capability_domains.items():
            self.assertIn(asset_id, assets_by_id)
            self.assertEqual("capability_domain", assets_by_id[asset_id].type)
            self.assertEqual(name, assets_by_id[asset_id].name)

    def test_repository_assets_cover_capability_inventory_by_domain(self):
        root = Path(__file__).resolve().parents[1]

        result = validate_assets.validate_project(root)
        assets, _ = validate_assets.load_assets(root)
        capabilities_by_domain: dict[str, set[str]] = {}
        for asset in assets:
            if asset.type == "capability":
                capabilities_by_domain.setdefault(asset.metadata["capability_domain"], set()).add(asset.name)

        expected_capabilities_by_domain = {
            "cd-service-entry-interaction": {
                "统一服务入口承接能力",
                "客服小艺拉起能力",
                "问题意图理解能力",
                "多轮问题澄清能力",
                "服务知识问答能力",
                "服务卡片展示能力",
                "服务入口路由能力",
                "智能服务调度能力",
                "跨端服务入口接入能力",
                "三方拉起服务入口能力",
            },
            "cd-proactive-touch": {
                "本地事件感知能力",
                "云侧事件识别能力",
                "故障风险识别能力",
                "舆情风险识别能力",
                "批量问题识别能力",
                "用户与设备圈选能力",
                "影响范围评估能力",
                "精准触达策略能力",
                "消息编排能力",
                "消息触达能力",
                "消息展示能力",
                "防打扰控制能力",
                "用户保护能力",
                "问题进展通知能力",
                "运营效果分析能力",
                "跨设备消息路由能力",
            },
            "cd-diagnosis": {
                "诊断模板管理能力",
                "诊断编排与执行能力",
                "故障树引擎能力",
                "原子能力调用能力",
                "端云联合诊断能力",
                "多设备联合诊断能力",
                "场景化解决方案能力",
                "诊断调度能力",
                "诊断结果生成能力",
                "诊断建议生成能力",
                "AI 日志分析能力",
                "诊断证据关联能力",
                "诊断模板灰度能力",
                "诊断模板回滚能力",
            },
            "cd-log-evidence": {
                "日志采集任务管理能力",
                "采集范围管理能力",
                "基础采集套餐能力",
                "业务采集套餐能力",
                "应用日志采集能力",
                "系统日志采集能力",
                "远程日志采集能力",
                "湖内日志采集能力",
                "日志压缩与打包能力",
                "日志上传能力",
                "日志采集状态追踪能力",
                "日志脱敏与隐私保护能力",
                "日志分析能力",
                "证据链生成能力",
                "反馈证据关联能力",
                "诊断证据关联能力",
                "日志证据闭环能力",
            },
            "cd-repair-closure": {
                "修复方案匹配能力",
                "一键修复能力",
                "参数修复能力",
                "配置修复能力",
                "用户引导修复能力",
                "远程协助修复能力",
                "修复动作编排能力",
                "修复风险控制能力",
                "修复结果验证能力",
                "修复状态回传能力",
                "修复失败转人工能力",
                "修复失败转现场能力",
                "修复闭环分析能力",
            },
            "cd-remote-collaboration": {
                "远程桌面能力",
                "远程诊断能力",
                "远程日志能力",
                "远程修复能力",
                "多设备屏幕共享能力",
                "多设备远程关联能力",
                "远程连接鉴权能力",
                "短信一键启动能力",
                "远程会话管理能力",
                "客服侧协同工作台能力",
                "远程服务连续链路能力",
                "远程处理记录能力",
            },
            "cd-onsite-trusted-repair": {
                "网点故障诊断能力",
                "网点工具鸿蒙化能力",
                "一键升级能力",
                "升级包管理能力",
                "升级包共享存储能力",
                "升级包传输优化能力",
                "不解压读取能力",
                "跨包升级与回退能力",
                "改制改号能力",
                "维修模式能力",
                "无密码维修模式能力",
                "数据保护能力",
                "数据恢复能力",
                "SSD / 主板更换数据保留能力",
                "不开机诊断能力",
                "维修权限控制能力",
                "维修过程状态回传能力",
                "维修结果验证能力",
            },
            "cd-status-feedback": {
                "用户反馈受理能力",
                "反馈分类与分发能力",
                "反馈状态管理能力",
                "问题进展跟踪能力",
                "问题进展通知能力",
                "服务状态可见能力",
                "维修状态查询能力",
                "器件真伪查询能力",
                "用户主动查看能力",
                "电话回访能力",
                "满意度闭环能力",
                "反馈与日志关联能力",
                "反馈与诊断关联能力",
                "反馈与维修关联能力",
                "服务闭环分析能力",
            },
            "cd-multi-device-plus8": {
                "多设备识别能力",
                "多设备关联能力",
                "跨设备消息路由能力",
                "跨设备服务入口能力",
                "跨设备诊断调度能力",
                "多设备联合诊断能力",
                "分布式通信货架能力",
                "+8 设备能力复用能力",
                "设备能力差异适配能力",
                "PC 小工具能力",
                "穿戴接小艺能力",
                "PC 接小艺能力",
                "穿戴跨设备云侧精准推送能力",
                "多设备协同检测提醒能力",
                "多设备远程协同能力",
            },
            "cd-ecosystem-trusted-service": {
                "三方服务信息查询能力",
                "设备维修状态开放能力",
                "器件真伪查询开放能力",
                "客服小艺开放能力",
                "三方服务咨询承接能力",
                "三方诊断能力接入能力",
                "开放接口鉴权能力",
                "开放能力权限控制能力",
                "调用审计能力",
                "数据边界控制能力",
                "隐私合规保护能力",
                "服务可信校验能力",
            },
            "cd-platform-engineering-governance": {
                "能力资产建模能力",
                "能力关系治理能力",
                "能力域管理能力",
                "能力标签管理能力",
                "能力视图生成能力",
                "能力复用度量能力",
                "场景覆盖度度量能力",
                "云配置能力",
                "灰度发布能力",
                "回滚能力",
                "插件化与按需加载能力",
                "版本兼容管理能力",
                "平台运行监控能力",
                "指标度量能力",
                "AI 辅助关系推导能力",
                "人工审核与发布能力",
                "模板生命周期管理能力",
                "权限与审计能力",
            },
        }

        self.assertEqual([], result.errors)
        for domain_id, expected_capabilities in expected_capabilities_by_domain.items():
            self.assertTrue(
                expected_capabilities.issubset(capabilities_by_domain.get(domain_id, set())),
                f"{domain_id} missing: {sorted(expected_capabilities - capabilities_by_domain.get(domain_id, set()))}",
            )


if __name__ == "__main__":
    unittest.main()
