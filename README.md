# AkGameStudio

AkGameStudio 是面向 Unreal Engine、PC 与移动端的 UGC 游戏平台工作室控制层。它定义 Agent 编制、任务协议、质量闸门、证据规范和分阶段路线；实际游戏工程在确定 Unreal 版本与首个产品范围后接入。

## 工作原则

- 人类负责产品方向、游戏品味、高风险审批和最终发布。
- Agent 负责拆解、实现、验证和证据整理。
- 生产者不能批准自己的工作。
- 没有真实构建与运行证据，就没有“完成”。
- 优先把规则写成编译、测试、Schema、权限和分支保护，而不是提示词。
- UGC 内容默认不可信，必须经过静态扫描、沙箱、预算检查和运行验证。

## 目录

- `studio.json`：工作室机器可读配置。
- `.studio/constitution.md`：不可绕过的工作室宪章。
- `.studio/agents/roster.json`：总管、PM、执行与校验 Agent 编制。
- `.studio/gates/gates.json`：质量闸门和风险放行规则。
- `.studio/templates/`：任务、Skill 与证据模板。
- `docs/platform-architecture.md`：UGC 平台目标架构。
- `roadmap/first-90-days.md`：首个 90 天落地路线。
- `tools/Test-Studio.ps1`：控制层结构自检。

## 立即开始

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\Test-Studio.ps1
```

第一阶段只做一个垂直切片：创作者在 PC 创建一个小型玩法包，平台完成校验、发布、下载，并让 PC 与移动端玩家进入同一玩法。先证明完整闭环，再扩展类型和生产规模。

## 接入真实 Unreal 工程前必须确定

1. Unreal Engine 精确版本与源码版/Launcher 版。
2. PC 目标系统与移动端目标（Android、iOS 或两者）。
3. 首发玩法类型与单局人数。
4. 联机、账号、存储、审核和分发后端方案。
5. PC 创作器与移动端是否都需要创作能力。

未确定这些输入前，不生成虚假的可编译工程或 CI 命令。