# 自建后端边界

## 首版逻辑服务

| 边界 | 权威数据 | Unreal 接入 |
|---|---|---|
| Identity | 账号、设备会话、封禁、短期令牌 | 登录与令牌刷新接口 |
| UGC Registry | Manifest、版本、依赖、审核、上下架 | 浏览、发布和解析接口 |
| Artifact | 分片上传、对象哈希、制品位置 | 上传会话与签名下载地址 |
| Session | 专用服务器分配、加入凭证、心跳 | 匹配、建房、加入、断线重连 |
| Moderation | 举报、审核任务、处罚、审计 | 举报与审核状态接口 |
| Telemetry | 崩溃、性能、玩法、创作漏斗 | 批量遥测入口 |

这些是领域边界，不要求首版立即部署为六个独立微服务。可以从模块化单体开始，但数据库表、API 契约和权限必须保持边界。

## 强制原则

- 外部 API 版本化，错误码机器可读。
- 所有写操作使用身份、授权、幂等键和审计记录。
- UGC 上传只进入隔离区，通过验证与审核后才能进入可发现目录。
- 专用服务器使用短期工作负载身份，不能持有长期管理员凭据。
- 客户端不能自行宣布比赛结果、UGC 审核通过、资产到账或处罚解除。
- 删除、下架和封禁保留可审计事件；高风险操作支持双人审批。

## 首批契约

1. `POST /v1/auth/sessions`
2. `POST /v1/ugc/uploads`
3. `PUT /v1/ugc/uploads/{uploadId}/parts/{part}`
4. `POST /v1/ugc/uploads/{uploadId}/complete`
5. `GET /v1/ugc/packages/{packageId}/versions/{version}`
6. `POST /v1/sessions/match`
7. `POST /v1/reports`
8. `POST /v1/telemetry/batches`

这里只固定职责，不固定字段。字段必须先由威胁模型、幂等和版本兼容评审后再进入 OpenAPI。
