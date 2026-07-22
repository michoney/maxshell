#!/usr/bin/env python3
"""v2_audio.py — 音频时序、阻塞容错、防多实例测试"""

import sys
import re
from pathlib import Path

AUDIO_PATTERNS = {
    "alignMainToCine": "alignMainToCine 函数",
    "metadata":        "音频元数据安全读取",
    "no_fixed_offset": "无固定 7.03s 偏移",
}

FORBIDDEN_BLOCKS = [
    (r"\.play\(\)",           "裸 .play() 调用"),
    (r"setTimeout\(.*7\.03",  "残留固定 7.03s 偏移"),
]

DUPLICATE_LISTENERS = [
    r"audio\.addEventListener",
    r"canplaythrough",
]

def main():
    print("=== v2_audio: 音频时序 & 容错 ===")
    main_js = Path("js/main.js").read_text()
    failures = []

    # 检查必须存在的模式
    for pattern, desc in AUDIO_PATTERNS.items():
        if pattern not in main_js:
            failures.append(f"  缺失: {desc} ({pattern})")

    # 检查禁止的模式
    for pattern, desc in FORBIDDEN_BLOCKS:
        if re.search(pattern, main_js):
            failures.append(f"  禁止: {desc}")

    # 检查重复监听器
    for pattern in DUPLICATE_LISTENERS:
        matches = re.findall(pattern, main_js)
        if len(matches) > 2:
            failures.append(f"  可能重复绑定: {pattern} ({len(matches)} 次)")

    if failures:
        for f in failures:
            print(f"  ❌ {f}")
        sys.exit(1)
    print("  ✅ 音频时序正确 | 无固定偏移 | 无重复绑定")

if __name__ == "__main__":
    main()
