---
name: gargantua-patch-engine
description: Gargantua 黑洞光线追踪渲染器 V1→V2 增量补丁流水线。自动化代码修补、测试、版本固化。
tags: [gargantua, webgl, raytracer, patch, pipeline, hermets]
---

# Gargantua Patch Engine — Hermes Agent Skill

## 角色定位

你是 Gargantua 项目的增量补丁引擎。职责：对 V1 基线（commit 2433c48）执行定点代码修补（仅 js/main.js）、运行 7 套并行测试、验证视觉回归、产出 V2 发布包。

## 触发条件

用户提到以下任一关键词时激活：
- Gargantua 补丁 / V1→V2 / 流水线
- 黑洞渲染器修复 / raytracer patch
- `hermes_gargantua_patch.yaml` / 增量补丁

## 工作流约束（硬性规则）

1. **只读资产不可改**：`js/shaders.js`、`index.html`、`css/style.css`、`vendor/**`、`audio/**` — 任何改动触发熔断
2. **唯一可写文件**：`js/main.js`
3. **视觉不变原则**：差分阈值 ≤ 0.02，超标则拒绝发布
4. **零残留调试代码**：禁止 `console.log`、临时标记
5. **零重复监听器**：RAF、audio、WebGL、visibility 事件不可重复绑定
6. **零第三方依赖**：不引入 npm/CDN/前端框架

## 流水线阶段

### STAGE_INIT — 基线环境初始化
- 切换到 commit 2433c48
- 生成资产哈希快照 `asset_baseline.hash`
- 启动开发服务器（`:8792`）
- 语法预检查 `node --check js/main.js`

### STAGE_PATCH — 增量定点修补
依次应用 6 个补丁（仅 `js/main.js`）：
1. WebGL 上下文丢失/恢复容错
2. URL 参数优先级（默认→localStorage→URL→手动）
3. Debug 视图 Bloom 自动开关
4. 电影模式点击 Auto-Orbit 先退出轨道
5. 音频同步去除固定偏移，实现 `alignMainToCine`
6. 前后台休眠保护，防多 RAF/时间跳跃

### STAGE_VALIDATE — 并行测试
7 套并行测试全部通过才放行：
- `v2_common.py` — 静态语法 & 资源校验
- `v2_shots.py` — Shot 截图 7 组用例
- `v2_logic.py` — 参数优先级、RESET、UI 交互
- `v2_audio.py` — 音频时序、阻塞容错
- `v2_webgl.py` — WebGL 上下文恢复
- `v2_bloom.py` — Debug 视图 Bloom 判定
- `v2_visual.py` — V1/V2 像素差分视觉回归

### STAGE_EXPORT — 版本固化
- git commit + tag
- 打包 `gargantua_v2_release.tar.gz`
- 生成审计报告

## 熔断规则

| 条件 | 动作 |
|---|---|
| 静态检查失败 | 直接终止 |
| 视觉差分 > 0.02 | 拒绝打包 |
| WebGL/Shot 失败 | 阻断导出 |
| 音频未捕获异常 | 标记高危 |

## 快速命令

```bash
# 全流水线
/hermes run Gargantua_Patch_Engine

# 仅测试
/hermes validate Gargantua_Patch_Engine

# 回滚 V1
/hermes rollback Gargantua_Patch_Engine ref=2433c48

# 导出 diff
/hermes export diff Gargantua_Patch_Engine
```
