# ADR-0001：Agent Studio 的目标项目上下文

- 状态：已批准
- 日期：2026-12-08

## 决策

- 使用源码版 Unreal Engine `5.8.1-release`。
- 引擎路径为 `E:\AkStudio\UnrealEngine`，`Build.version` 已验证为 `5.8.1`，Git 描述为 `5.8.1-release`。
- 首发平台为 Windows、Android 与 iOS。
- 产品只支持纯联机玩法，使用专用服务器权威模型。
- PC 同时交付游戏内编辑器和独立创作客户端，两者共享 `AkCreator`、Manifest 和验证协议。
- 后端自建，客户端不拥有账号、UGC 发布状态、经济或处罚等权威数据。
- UGC 作者不能注入任意原生代码；扩展能力通过版本化组件、受限 Blueprint API 与事件/动作 DSL 提供。

## 移动最低档位

`M0` 为暂定工程基线：

- Android：Android 10+、ARM64、Vulkan 1.1、6 GB RAM、Adreno 618/Mali-G76 或同级。
- iOS：iOS 16+、A13、4 GB RAM、参考 iPhone 11。
- 两者首版目标均为核心联机玩法稳定 `30 FPS`。

最终支持清单只由真实设备测试决定；“能安装”不等于“支持”。每台最低档设备必须完成 `20` 分钟联机对局、网络切换、后台恢复、温升、峰值内存和耗电检查。

## 对 Agent Studio 的影响

- 本文只为 Agent 提供任务拆解、审查和验证所需上下文，不授权在本仓库创建 Unreal 项目。
- Unreal 项目、后端服务和部署工程必须在各自明确指定的产品仓库中修改。
- Android 任务必须检查 AutoSDK/NDK/JDK、签名环境和真实设备证据。
- iOS 任务必须检查 macOS/Xcode 构建节点、签名证书和真实设备矩阵。
- 游戏内编辑器与独立创作客户端必须共享 Manifest 和验证协议，防止协议分叉。
- 后端存储、数据库、队列和部署技术仍需独立 ADR，不由 Agent Studio 擅自选型。
