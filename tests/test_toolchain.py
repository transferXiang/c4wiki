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


if __name__ == "__main__":
    unittest.main()
