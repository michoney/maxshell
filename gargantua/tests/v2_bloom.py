#!/usr/bin/env python3
"""v2_bloom.py — Debug 视图 Bloom 开关判定测试"""

import sys
import re
from pathlib import Path

CHECKS = [
    ("debug[3-9]",       "Debug≥3 应关闭 Bloom"),
    ("bloom",            "Bloom 控制逻辑"),
    ("renderer",         "渲染器引用"),
]

FORBIDDEN = [
    (r"bloom\s*=\s*true", "Bloom 硬编码为 true（应条件判断）"),
]

def main():
    print("=== v2_bloom: Debug Bloom 开关 ===")
    main_js = Path("js/main.js").read_text()
    failures = []

    for pattern, desc in CHECKS:
        if not re.search(pattern, main_js, re.IGNORECASE):
            failures.append(f"  缺失: {desc} ({pattern})")

    for pattern, desc in FORBIDDEN:
        if re.search(pattern, main_js):
            failures.append(f"  {desc}")

    if failures:
        for f in failures:
            print(f"  ❌ {f}")
        sys.exit(1)
    print("  ✅ Debug 视图 Bloom 自动开关判定正常")

if __name__ == "__main__":
    main()
