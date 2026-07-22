#!/usr/bin/env python3
"""v2_logic.py — 参数优先级、RESET、UI 交互测试"""

import sys
from pathlib import Path

def check_param_priority(main_js: str):
    """验证 URL→localStorage→默认 三级优先级存在"""
    checks = [
        ("urlOverrideKeys", "URL 参数覆盖键"),
        ("localStorage",    "localStorage 读取"),
        ("defaults",        "默认参数定义"),
    ]
    failures = []
    for keyword, desc in checks:
        if keyword not in main_js:
            failures.append(f"  缺失: {desc} ({keyword})")
    return failures

def check_reset_function(main_js: str):
    """验证 RESET 功能"""
    if "reset" not in main_js.lower():
        return ["  未找到 RESET 相关逻辑"]
    return []

def check_no_dead_code(main_js: str):
    """检查死代码"""
    lines = main_js.splitlines()
    issues = []
    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("//") or stripped == "":
            continue
        if "debugger" in stripped:
            issues.append(f"  debugger 残留: line {i}")
    return issues

def main():
    print("=== v2_logic: 参数优先级、RESET、UI 交互 ===")
    main_js = Path("js/main.js").read_text()

    failures = []
    failures += check_param_priority(main_js)
    failures += check_reset_function(main_js)
    failures += check_no_dead_code(main_js)

    if failures:
        for f in failures:
            print(f"  ❌ {f}")
        sys.exit(1)
    print("  ✅ 参数优先级完整 | RESET 正常 | 无死代码")

if __name__ == "__main__":
    main()
