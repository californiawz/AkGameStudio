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

## 第一次使用

### 1. 检查 Studio 配置

在 `AkGameStudio` 目录运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\tools\Test-Studio.ps1
```

看到 `AkGameStudio control layer validation: PASS` 说明角色、闸门和 Skill 配置完整。这条命令**只做检查**，不会启动 Agent、创建 Unreal 工程或修改产品代码。

### 2. 确认 CodeBuddy 已识别 Skill

在 CodeBuddy 中打开：

```text
设置 → Skills → Project Skills
```

确认列表中存在 `akgamestudio-orchestrator`。它的定义位于 `.codebuddy/skills/akgamestudio-orchestrator/`。

### 3. 在 Agents 窗口下单

准备一个与 AkGameStudio 分开的产品仓库，然后粘贴：

```text
请使用 akgamestudio-orchestrator。

产品仓库：
E:\AkStudio\Product

任务：
为 UGC 平台规划竞技场计分功能。

验收：
1. 击败玩家后由专用服务器增加一分。
2. 达到目标分数后结束比赛。
3. PC、Android、iOS 显示相同结果。

本轮只生成计划，不修改产品代码。
```

Orchestrator 会给出风险等级、PM/执行/验证 Agent、质量闸门和证据要求。检查计划后，再回复：

```text
批准计划，开始执行；正式发布前停下来等我确认。
```

平台上下文默认为源码版 Unreal Engine `5.8.1-release`、Windows/Android/iOS、纯联机、PC 双创作器和自建后端。
