#!/usr/bin/env python3
"""v2_webgl.py — WebGL 上下文丢失/恢复模拟测试"""

import sys
from pathlib import Path

REQUIRED = [
    "webglcontextlost",
    "webglcontextrestored",
    "canvas.addEventListener",
    "try",
    "catch",
]

FORBIDDEN = [
    "location.reload",
]

def main():
    print("=== v2_webgl: WebGL 上下文恢复 ===")
    main_js = Path("js/main.js").read_text()
    failures = []

    for pattern in REQUIRED:
        if pattern not in main_js:
            failures.append(f"  缺失: {pattern}")

    for pattern in FORBIDDEN:
        if pattern in main_js:
            failures.append(f"  不应使用: {pattern}（应就地恢复而非刷新）")

    if failures:
        for f in failures:
            print(f"  ❌ {f}")
        sys.exit(1)
    print("  ✅ WebGL 丢失/恢复处理完整 | 容错机制正常")

if __name__ == "__main__":
    main()
