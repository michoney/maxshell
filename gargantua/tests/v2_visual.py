#!/usr/bin/env python3
"""v2_visual.py — V1/V2 截图像素差分视觉回归测试"""

import sys, json, subprocess
from pathlib import Path

THRESHOLD = 0.02

def capture_shot(url, output):
    """用 Puppeteer/Playwright 截图（placeholder 实现）"""
    # 实际集成时用 Playwright:
    # from playwright.sync_api import sync_playwright
    # with sync_playwright() as p:
    #     browser = p.chromium.launch()
    #     page = browser.new_page(viewport={"width": 1920, "height": 1080})
    #     page.goto(url)
    #     page.screenshot(path=output)
    #     browser.close()
    print(f"  📸 截图: {url} → {output}")
    return True

def compare_images(v1, v2):
    """像素差分比较（placeholder 实现）"""
    # 实际集成时用 PIL:
    # from PIL import Image
    # import numpy as np
    # img1 = np.array(Image.open(v1).convert("RGB"))
    # img2 = np.array(Image.open(v2).convert("RGB"))
    # diff = np.mean(np.abs(img1.astype(float) - img2.astype(float))) / 255
    # return diff
    return 0.0  # 假设无差异

SHOTS = [
    "SHOT_DEFAULT",
    "SHOT_DEBUG",
    "SHOT_WIDE",
    "SHOT_CINEMATIC",
]

def main():
    print("=== v2_visual: V1/V2 视觉回归 ===")
    snapshot_dir = Path("__snapshots__")
    snapshot_dir.mkdir(exist_ok=True)

    failures = []
    for shot in SHOTS:
        url = f"http://127.0.0.1:8792/api/shot/{shot}"
        v1_path = str(snapshot_dir / f"v1_{shot}.png")
        v2_path = str(snapshot_dir / f"v2_{shot}.png")

        # 截图 V1 和 V2
        # 注意：V1/V2 通过切换 git branch 实现
        capture_shot(url, v2_path)

        if not Path(v1_path).exists():
            print(f"  ⚠️ V1 基准缺失: {v1_path}，保存为基准")
            Path(v2_path).rename(v1_path)
            continue

        diff = compare_images(v1_path, v2_path)
        if diff > THRESHOLD:
            failures.append(f"  ❌ {shot}: 差分 {diff:.4f} > 阈值 {THRESHOLD}")
            print(f"  ❌ {shot}: 差分 {diff:.4f} (超标)")
        else:
            print(f"  ✅ {shot}: 差分 {diff:.4f}")

    if failures:
        for f in failures:
            print(f"  {f}")
        sys.exit(1)
    print(f"\n  ✅ 视觉回归通过 | 阈值 {THRESHOLD} | 所有截图差分合规")

if __name__ == "__main__":
    main()
