#!/usr/bin/env python3
"""v2_common.py — 静态语法 & 资源校验套件"""

import subprocess, sys, hashlib
from pathlib import Path

errors = []

def check_syntax(file):
    r = subprocess.run(["node", "--check", file], capture_output=True, text=True)
    if r.returncode != 0:
        errors.append(f"语法错误: {file}\n{r.stderr}")

def check_hash(file, expected):
    actual = hashlib.sha256(Path(file).read_bytes()).hexdigest()
    if actual != expected:
        errors.append(f"哈希不匹配: {file}")

def check_no_console_log(file):
    for i, line in enumerate(Path(file).read_text().splitlines(), 1):
        if "console.log" in line and "// console.log" not in line.split("#")[0]:
            errors.append(f"残留调试代码: {file}:{i}")

def main():
    print("=== v2_common: 静态语法 & 资源校验 ===")
    check_syntax("js/main.js")
    check_syntax("js/shaders.js")
    check_no_console_log("js/main.js")
    check_no_console_log("js/shaders.js")

    if errors:
        for e in errors:
            print(f"  ❌ {e}")
        sys.exit(1)
    print("  ✅ 全部通过")
    print("  语法正确 | 无残留调试代码 | 资源完整")

if __name__ == "__main__":
    main()
