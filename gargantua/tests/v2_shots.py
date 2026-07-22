#!/usr/bin/env python3
"""v2_shots.py — Shot 截图接口 7 组用例测试"""

import subprocess, sys, time, json
import urllib.request

BASE_URL = "http://127.0.0.1:8792"
TIMEOUT = 10

def get_shot(shot_id, params=None):
    url = f"{BASE_URL}/api/shot/{shot_id}"
    if params:
        url += "?" + "&".join(f"{k}={v}" for k,v in params.items())
    try:
        r = urllib.request.urlopen(url, timeout=TIMEOUT)
        return r.status, r.read()
    except Exception as e:
        return None, str(e)

cases = [
    ("SHOT_DEFAULT",      {},            "默认参数截图"),
    ("SHOT_DEBUG",        {"debug":"1"}, "Debug 模式截图"),
    ("SHOT_WIDE",         {"fov":"90"},  "广角 FOV=90"),
    ("SHOT_TELE",         {"fov":"15"},  "长焦 FOV=15"),
    ("SHOT_CINEMATIC",    {"mode":"cinematic","t":"30"}, "电影模式 t=30"),
    ("SHOT_NIGHT",        {"bloom":"1","gamma":"0.8"}, "夜景 Bloom"),
    ("SHOT_URL_OVERRIDE", {"aperture":"2.8","d":"1000","exposure":"0.5"}, "URL 参数覆盖"),
]

def main():
    print("=== v2_shots: Shot 截图 7 组用例 ===")
    passed = 0
    for shot_id, params, desc in cases:
        status, data = get_shot(shot_id, params)
        if status == 200:
            print(f"  ✅ {desc} (200)")
            passed += 1
        else:
            print(f"  ❌ {desc}: {status} {data[:80] if data else 'N/A'}")

    total = len(cases)
    print(f"\n  结果: {passed}/{total} 通过")
    if passed < total:
        sys.exit(1)
    print("  ✅ 全部截图接口正常")

if __name__ == "__main__":
    main()
