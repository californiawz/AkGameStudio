# AkGameStudio 路由参考

## 输入类别

| 类别 | 执行 Agent | 领域验证 Agent | 最低风险 | 额外闸门 |
|---|---|---|---|---|
| `unreal-runtime` | `exec-unreal-runtime` | `verify-architecture` | `R2` | Unreal 构建 |
| `ugc-framework` | `exec-ugc-framework` | `verify-architecture` | `R2` | UGC |
| `creator-tools` | `exec-creator-tools` | `verify-gameplay` | `R2` | UGC、真人试玩 |
| `gameplay` | `exec-gameplay` | `verify-gameplay` | `R1` | 真人试玩 |
| `online` | `exec-online` | `verify-architecture` | `R2` | Unreal 构建 |
| `mobile` | `exec-mobile` | `verify-platform` | `R2` | 平台真机 |
| `build` | `exec-build` | `verify-build` | `R1` | Unreal 构建 |
| `content` | `exec-content` | `verify-gameplay` | `R1` | UGC、真人试玩 |
| `release` | `exec-build` | `verify-release` | `R3` | 正式发布 |

所有任务固定增加 `verify-requirements` 和 `verify-build`。执行 Agent 不能担任同一任务的验证 Agent。

## 风险提升

- 任务声明的风险只能被提升，不能被规划器降低。
- Android 或 iOS 任务至少为 `R2`，必须提供真实设备矩阵。
- 正式发布至少为 `R3`，必须由 `human-release-owner` 批准。
- `R2` 和 `R3` 必须由 `human-tech-lead` 批准。
- 玩家可见任务必须由 `human-game-director` 试玩或明确验收。

## 请求 JSON

必填字段：

- `id`
- `title`
- `goal`
- `playerValue`
- `productRepository`
- `riskLevel`
- `categories`
- `targetPlatforms`
- `acceptanceScenarios`

可选字段：

- `outOfScope`
- `maxParallelAgents`
- `release`

复制 `assets/request.example.json` 创建请求。调用：

```powershell
$SkillRoot = "<当前 akgamestudio-orchestrator Skill 目录>"
$StudioRoot = "<AkGameStudio 根目录>"
python "$SkillRoot\scripts\plan_task.py" `
  --studio-root "$StudioRoot" `
  --request <request.json> `
  --output <plan.json>
```

规划器不修改产品仓库，只生成编排计划。实际执行前必须确认 `productRepository` 存在、Git 状态可读，并将所有实现写入该仓库。

## 产品仓库边界

- 将 AkGameStudio 仓库视为规则与审计仓库。
- 将 `productRepository` 视为实现仓库。
- 未获得单独明确指令，不在 AkGameStudio 中创建 `.uproject`、游戏模块、后端服务或产品资产。
- 如果产品仓库路径缺失或无法确认，停在 `G0-intake`，不得自行选择目录。
