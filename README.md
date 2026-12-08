# AkGameStudio

AkGameStudio 是基于源码版 Unreal Engine `5.8.1-release`、面向 Windows、Android 与 iOS 的纯联机 UGC 游戏平台。仓库同时包含工作室控制层与可编译 Unreal C++ 工程骨架。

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
- `docs/backend-boundaries.md`：自建后端权威边界。
- `docs/decisions/`：已批准的架构决策记录。
- `roadmap/first-90-days.md`：首个 90 天落地路线。
- `Unreal/`：UE `5.8.1` 项目、Targets 与插件模块。
- `tools/Test-Studio.ps1`：控制层结构自检。
- `tools/Test-UnrealEnvironment.ps1`：源码引擎与项目环境自检。
- `tools/Generate-UnrealProjectFiles.ps1`：生成 IDE 工程文件。
- `tools/Build-Unreal.ps1`：统一构建入口。

## 立即开始

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\Test-Studio.ps1
powershell -ExecutionPolicy Bypass -File .\tools\Test-UnrealEnvironment.ps1
powershell -ExecutionPolicy Bypass -File .\tools\Generate-UnrealProjectFiles.ps1
powershell -ExecutionPolicy Bypass -File .\tools\Build-Unreal.ps1 -Target Editor -Platform Win64 -Configuration Development
```

其他 Targets：

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\Build-Unreal.ps1 -Target Client -Platform Win64
powershell -ExecutionPolicy Bypass -File .\tools\Build-Unreal.ps1 -Target Server -Platform Win64
powershell -ExecutionPolicy Bypass -File .\tools\Build-Unreal.ps1 -Target Creator -Platform Win64
powershell -ExecutionPolicy Bypass -File .\tools\Build-Unreal.ps1 -Target Client -Platform Android
powershell -ExecutionPolicy Bypass -File .\tools\Build-Unreal.ps1 -Target Client -Platform IOS
```

Android 构建依赖已锁定的 AutoSDK/NDK/JDK 与签名环境；iOS 最终制品需要 macOS/Xcode 构建节点和签名材料。

第一阶段只做一个垂直切片：创作者在 PC 创建一个小型玩法包，平台完成校验、发布、下载，并让 PC、Android 与 iOS 玩家进入同一玩法。先证明完整闭环，再扩展类型和生产规模。

仍需产品负责人确定首个竞技场玩法 Brief、单局人数、服务器区域与成本上限，以及真实最低设备清单。