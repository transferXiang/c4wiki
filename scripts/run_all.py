#!/usr/bin/env python3
"""DFS 能力资产治理工作流 — 一键执行完整流程

用法:
  python scripts/run_all.py              # 完整流程
  python scripts/run_all.py --skip-mcp   # 跳过 MCP 分析
"""

from __future__ import annotations

import subprocess
import sys
from collections.abc import Callable
from pathlib import Path

try:
    from . import analyze_model, gen_likec4, validate_assets
except ImportError:
    import analyze_model  # type: ignore
    import gen_likec4  # type: ignore
    import validate_assets  # type: ignore


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"


def run_step(name: str, action: Callable[[], int]) -> bool:
    print(f"\n{'=' * 60}")
    print(f"  [{name}]")
    print(f"{'=' * 60}")
    return_code = action()
    if return_code != 0:
        print(f"\n  [FAIL] {name} 失败 (exit code {return_code})")
        return False
    print(f"  [OK] {name} 完成")
    return True


def _module_main(entrypoint: Callable[[], int], script_name: str) -> Callable[[], int]:
    def action() -> int:
        original_argv = sys.argv
        try:
            sys.argv = [str(SCRIPTS / script_name)]
            return entrypoint()
        finally:
            sys.argv = original_argv

    return action


def main() -> int:
    skip_mcp = "--skip-mcp" in sys.argv

    steps = [
        ("① 资产基础校验", _module_main(validate_assets.main, "validate_assets.py")),
        ("② 模型深层分析", _module_main(analyze_model.main, "analyze_model.py")),
        ("③ LikeC4 生成", _module_main(gen_likec4.main, "gen_likec4.py")),
    ]

    all_ok = True
    for name, args in steps:
        if not run_step(name, args):
            all_ok = False
            break

    print(f"\n{'=' * 60}")
    if all_ok:
        print("  工作流完成 — 所有步骤通过。")
        print("  运行 npx likec4 start 预览生成结果。")
    else:
        print("  工作流中断 — 请修复上述错误后重试。")
    print(f"{'=' * 60}\n")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
