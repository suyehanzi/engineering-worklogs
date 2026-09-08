# AI 工具配置与 PaySys 云部署

[案例目录](../CASE-STUDIES.md) · [首页](../../README.md)

## 工作范围

围绕客户工具接入、使用流程和后台管理开展配置与开发，包含服务接入排障、PaySys 自托管部署，以及日志和流程规则建设。

## 服务接入与客户使用流程

[2026-05-08 的记录](../../records/2026-05-08-ai-service-routing-workflow.md)保留一次接入失败的排查。客户端使用的服务凭据与所配置的兼容接口路径不匹配，调整路由后请求返回成功响应。

同一天还整理了客户使用入口和操作说明：

- 将网页聊天入口连接到已有服务后端。
- 减少客户界面中不必要的模型选择，使使用路径更清楚。
- 区分管理员配置与客户使用入口。
- 整理使用量展示、并发、图片生成限制和人工补充服务的说明。

记录中的按用户分隔方案属于当时的规划，不能据此推断所有账号管理功能已在该次任务上线。历史请求成功也不代表当前服务状态已核验。

## PaySys 自托管系统

此前项目经历包含自托管订阅中继与客户访问管理系统，使用 TypeScript、Next.js 和 SQLite，支持客户访问、管理员管理、数据存储和访问令牌管理。

个人承担的工作包括：

- 完成云服务器上的部署与自托管运行。
- 实现客户访问和后台管理，区分客户与管理员的权限边界。
- 整理审计日志、备份检查和恢复流程。
- 整理测试与部署脚本，便于后续维护与交接。

本仓库没有随附 PaySys 完整源码、部署配置或当时测试报告，因此不补写未确认的云厂商、部署架构、压力测试数据和测试覆盖率。

## 从配置到交付

| 环节 | 要回答的问题 | 对应材料 |
| --- | --- | --- |
| 服务接入 | 客户端是否请求了正确路径 | 有日期的接入排障记录 |
| 客户入口 | 选项和使用说明是否清楚 | 入口与模型展示的历史记录 |
| 后台管理 | 客户和管理员的操作范围是否区分 | PaySys 项目经历说明 |
| 部署维护 | 如何运行、追查问题和恢复 | 云部署、审计与备份经历说明 |
| 持续协作 | 变更、结果和待办是否有记录 | 模板、工作方法与真实摘录 |

## 工作流配置的其他应用

在工作中使用自编程序每月处理上万条 Excel 数据并自动分类；协助同事建立资料流转、自拍照材料识别、小红书内容整理与发布记录等流程。现有说明没有给出图片识别模型、准确率或训练过程，只按应用与流程实践描述。

[表格生成记录](../../records/2026-06-10-spreadsheet-automation-desktop-rebuild.md)提供一次独立任务作参考；[日志同步案例](worklog-sync-review.md)说明执行规则、过滤和每周回查如何用于日常工作。

## English Summary

Configured service access and customer workflows, including correcting an endpoint mismatch recorded on 2026-05-08. Separate PaySys experience covers TypeScript, Next.js, SQLite, cloud deployment, access management, audit logs, backups, and deployment scripts. This documents application and operational work without claiming model training, production benchmarks, or verified test coverage.
