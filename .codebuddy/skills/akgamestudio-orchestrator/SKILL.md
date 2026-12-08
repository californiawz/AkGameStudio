---
name: akgamestudio-orchestrator
description: This skill should be used when a user asks AkGameStudio to plan, coordinate, implement, verify, or release work for an Unreal Engine UGC game platform, especially when the request needs multiple PM, execution, and independent verification agents across PC, Android, iOS, online services, creator tools, gameplay, content, build, or release work.
---

# AkGameStudio Orchestrator

将自然语言游戏开发需求转换为可审计的多 Agent 执行计划，并按 AkGameStudio 宪章推动任务经过独立验证和人工审批。仅编排目标产品仓库；不要在 AkGameStudio 规则仓库内创建产品工程。

## 1. 确认仓库边界

1. 将包含当前 `SKILL.md` 的目录记为 `skillRoot`。
2. 定位包含 `studio.json` 和 `.studio/` 的 AkGameStudio 根目录：项目级安装时向上查找；用户级安装时读取用户提供的路径或环境变量 `AKGAMESTUDIO_ROOT`。缺少时停在 `G0-intake` 并询问该路径。
3. 要求用户提供独立的 `productRepository`。缺少该路径时停在 `G0-intake` 并只询问这一阻塞项。
4. 验证产品仓库存在并读取其 Git 状态、项目规则和必要入口文件。
5. 将 AkGameStudio 视为规则与审计仓库；将产品仓库视为唯一实现仓库。
6. 未获得针对产品仓库的明确授权，不创建 `.uproject`、游戏模块、后端服务、部署工程或产品资产。

## 2. 加载最小上下文

始终读取：

- `studio.json`
- `.studio/constitution.md`
- `.studio/agents/roster.json`
- `.studio/gates/gates.json`
- `.studio/templates/task.yaml`
- `.studio/templates/evidence-manifest.yaml`

按需读取：

- 涉及 UGC、平台或 Creator 时读取 `docs/platform-architecture.md`。
- 涉及在线服务时读取 `docs/backend-boundaries.md`。
- 涉及平台基线时读取 `docs/decisions/ADR-0001-platform-baseline.md`。
- 需要类别、风险或路由细节时读取 `references/routing.md`。

只加载当前任务需要的部分，不审计无关文档。

## 3. 完成接单

复述并确认以下字段：

- 目标与玩家价值
- 非目标
- 产品仓库
- 目标平台
- 可观察的 Given/When/Then 验收场景
- 初始风险级别
- 任务类别
- 人类主观验收点

不要把“提升体验”“支持主流玩法”等抽象描述直接交给执行 Agent。将其改写成可观察结果。只在缺少阻塞字段时提问，其余信息从产品仓库和已确认上下文中获取。

## 4. 生成确定性编排计划

1. 复制 `assets/request.example.json` 的结构形成请求 JSON。
2. 将请求与计划存入 `.studio/evidence/<task-id>/request.json` 和 `plan.json`，除非用户指定其他审计位置。
3. 运行：

```powershell
$SkillRoot = "<当前 akgamestudio-orchestrator Skill 目录>"
$StudioRoot = "<AkGameStudio 根目录>"
python "$SkillRoot\scripts\plan_task.py" `
  --studio-root "$StudioRoot" `
  --request "$StudioRoot\.studio\evidence\<task-id>\request.json" `
  --output "$StudioRoot\.studio\evidence\<task-id>\plan.json"
```

4. 检查规划器是否提升风险。不得手动降低规划器给出的 `effective` 风险。
5. 检查执行 Agent、验证 Agent、闸门和人工批准人均存在于工作室配置中。

规划器失败时修正请求或配置，不绕过验证逻辑。

## 5. 建立任务板

一次性创建所有已知阶段任务：

1. `intake`：需求保真与风险确认。
2. `planning`：产品、技术、UGC 内容计划。
3. `implementation`：按互不冲突的模块拆分执行任务。
4. `independent-verification`：为每个执行任务建立独立验证任务。
5. `human-review`：仅在计划要求时创建。
6. `release`：仅在 `G7-release` 存在时创建。

设置依赖关系，使验证任务阻塞合并，人工审批阻塞高风险放行。执行并发不得超过计划的 `maxParallelExecutors`。

## 6. 路由 Agent

- 将 `chief-of-staff` 映射为主对话中的编排者，不让其直接实现或自我批准。
- 为 PM 任务委派只读分析，输出验收、影响范围、测试和回滚计划。
- 为执行任务委派可编辑 Agent，明确产品仓库、允许路径、禁止路径、验收场景、测试命令和最大轮次。
- 对未知实现位置先委派 Explore 类型只读调查，再开始修改。
- 为验证任务启动与执行 Agent 不同的 Agent，默认只读并直接读取需求、差异和运行证据。
- 将修复作为新的执行轮次，不允许验证 Agent 暗中修改后批准。
- 在所有 Agent 提示中显式传递用户语言、角色 ID、产品仓库和完成定义。

同一任务连续三轮不能通过同一道闸门时停止自动重试，保留证据并升级给 `human-tech-lead`。

## 7. 执行质量闸门

按 `plan.json.requiredGates` 顺序执行：

- `G0-intake`：字段完整、风险和预算明确。
- `G1-plan`：模块、实现、测试、回滚和人工验收点明确。
- `G2-source`：格式、静态检查、禁用 API、秘密扫描和模块边界。
- `G3-unreal-build`：UBT、Automation、资产验证、Cook、Package 和启动冒烟。
- `G4-ugc`：Schema、依赖/API 允许列表、资源预算、沙箱和包完整性。
- `G5-platform`：PC 运行及 Android/iOS 真实设备性能、内存、温升和恢复。
- `G6-human-playtest`：乐趣、清晰度、手感、可访问性和创作体验。
- `G7-release`：提交、制品哈希、报告、风险、回滚和具名批准人。

失败闸门必须阻塞后续阶段。口头说明不算证据；移动编辑器模拟不算真机证据。

## 8. 收集与判定证据

依据 `.studio/templates/evidence-manifest.yaml` 记录：

- 源提交和引擎版本
- 命令、退出码和报告
- 构建制品及哈希
- 日志、截图和视频
- 性能报告和真实设备矩阵
- 验收场景到证据的逐条映射
- 已知风险和回滚步骤
- 执行者、独立验证者和具名批准人

只允许验证 Agent 输出 `PASS`、`FAIL` 或 `ESCALATE`。所有要求通过且审批完成后才将任务标记为完成。

## 9. 沉淀 Skill

某种方法第一次成功时，按 `.studio/templates/skill.md` 创建 `candidate` Skill。只有在第二个独立任务复用成功、独立验证通过并获得人类批准后，才将其升级为 `approved`。

## 停止条件

遇到以下情况立即停止相关阶段并升级：

- 产品仓库不明确或与 AkGameStudio 相同
- 用户目标或验收存在影响实现方向的歧义
- 需要生产凭据、支付、数据销毁或不可逆迁移
- 连续三轮验证失败
- 缺少 Android/iOS 真机证据却要求宣称跨平台完成
- 发布计划缺少具名人类批准或回滚方案
