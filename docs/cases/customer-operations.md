# 个人工作室的客户服务与交付

[案例目录](../CASE-STUDIES.md) · [首页](../../README.md)

## 经历概况

以个人工作室形式提供电脑排障、流程自动化和 AI 工具配置服务。此前一人维护 50+ 客户，累计服务数百名客户，承担从需求沟通到配置、交付和售后处理的工作。

规模来自此前经历说明。维护中的客户数量与累计服务人数是不同口径，不能相加，也不能推算当前规模；客户台账未公开。

## 面临的问题

客户常从“访问不了”“工具不能用”等现象开始描述需求。设备、浏览器和服务方案不同，同一种表面故障可能对应不同配置问题。一人负责多名客户时，还需要保留每项工作的状态，避免反复询问或遗漏售后事项。

## 个人承担的工作

- 收集需求与故障现象，将零散描述整理为待处理任务。
- 根据所用账号和会员服务方案完成工具配置与交付，说明使用方式。
- 记录排查步骤、进度状态、交付说明和后续处理事项。
- 处理指纹浏览器、系统代理和工具接入等远程故障。
- 将有复用价值的处理过程整理为文字说明，供后续服务参考。

## 服务流程

| 阶段 | 工作内容 | 记录关注点 |
| --- | --- | --- |
| 需求整理 | 明确客户希望完成的操作和遇到的现象 | 目标、设备类别、失败步骤 |
| 配置与排查 | 核对工具配置，拆分检查步骤 | 尝试、观察结果、下一步 |
| 交付说明 | 整理客户可执行的步骤 | 使用入口、必要设置、使用限制 |
| 售后跟进 | 处理未完成事项或复发问题 | 当前状态、已知问题、后续行动 |
| 复盘 | 保留可复用的原因与处理过程 | 适用场景、结果、待确认条件 |

这张表整理已有工作方式，不表示已经搭建独立工单平台或设定正式响应时限。

## 一个具体问题如何推进

客户反馈指纹浏览器无法正常访问，系统代理也未解决问题。排查后，在该环境启用 TUN 模式恢复了访问。重点是将“不能用”拆到浏览器、系统代理和网络路由层面，再根据实际访问结果判断设置是否有效。

[完整排障案例](network-troubleshooting.md)单独保留问题与结果，避免把一次解决方案泛化成所有客户的默认配置。

## 结果与相关材料

这段经历体现持续承担客户配置、交付和故障处理的工作范围。当前材料未独立核验成交率、收入和响应效率，也没有测算节省工时。

- [服务接入排障与使用流程记录](../../records/2026-05-08-ai-service-routing-workflow.md)
- [工具配置与 PaySys 部署实践](ai-tooling-paysys.md)
- [工作日志与跟进方法](../WORKLOG-METHOD.md)

## English Summary

Operated a solo support and tool-configuration studio. Historical self-reported scope included maintaining 50+ customers and serving hundreds cumulatively. Work covered requirements, configuration, delivery instructions, troubleshooting, and follow-up records. Public material explains the process without exposing customer records or independently verifying business performance metrics.
