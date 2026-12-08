# AkGameStudio

AkGameStudio 是一个服务于 Unreal UGC 游戏平台研发的 Game Agent Studio。它只负责定义 Agent 编制、协作协议、质量闸门、Skill、证据标准和实施路线，不包含也不代替实际 Unreal 项目。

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
- `docs/platform-architecture.md`：供 Agent 使用的 UGC 平台目标架构上下文。
- `docs/backend-boundaries.md`：供 Agent 使用的自建后端权威边界。
- `docs/decisions/`：已确认的产品与技术上下文。
- `roadmap/first-90-days.md`：Game Agent Studio 首个 90 天落地路线。
- `.codebuddy/skills/akgamestudio-orchestrator/`：可调用的任务接单、路由、闸门与证据编排 Skill。
- `tools/Test-Studio.ps1`：Agent Studio 控制层结构自检。

## 立即开始

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\Test-Studio.ps1
```

在 WorkBuddy/CodeBuddy 中使用项目 Skill 时，提供独立的产品仓库路径并提出游戏开发任务，例如“按 AkGameStudio 工作流，为 `E:\\AkStudio\\Product` 规划并实现竞技场计分”。Orchestrator 会完成风险提升、角色路由、闸门计划和证据要求；缺少产品仓库时停在接单阶段，不会在本仓库创建产品工程。

也可以先复制 `.codebuddy/skills/akgamestudio-orchestrator/assets/request.example.json`，再运行确定性规划器生成 `plan.json`。平台上下文固定为源码版 Unreal Engine `5.8.1-release`、Windows/Android/iOS、纯联机、PC 双创作器和自建后端。

第一阶段只编排一个垂直切片：创作者在 PC 创建小型玩法包，平台完成校验、发布、下载，并让 PC、Android 与 iOS 玩家进入同一玩法。