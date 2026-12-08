# ADR-0001：平台与产品基线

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

## 影响

- Windows 可以直接使用当前源码引擎构建。
- Android 还需锁定 AutoSDK/NDK/JDK 与签名环境。
- iOS 必须提供受控 macOS/Xcode 构建节点、签名证书和设备矩阵；Windows 主机不能独立完成最终 iOS 制品。
- 独立创作客户端使用单独 Target，但复用项目与插件模块，防止协议分叉。
- 后端存储、数据库、队列和部署技术仍需独立 ADR，不在客户端骨架中绑定供应商。
