# 能力与材料对应表 | Evidence Map

[首页](../README.md) · [案例目录](CASE-STUDIES.md) · [真实记录索引](../records/README.md)

按工作能力选择材料。表中的“记录”指历史摘录中的过程与结果摘要；“经历整理”指此前提供的个人经历；“仓库文件”指当前可以直接阅读的模板、脚本和配置。

## 优先阅读

| 能力方向 | 具体材料 | 适合关注的细节 | 材料类型 |
| --- | --- | --- | --- |
| 项目与客户运行 | [客户服务与交付](cases/customer-operations.md) | 如何收集需求、分解问题、记录状态和跟进交付 | 经历整理 |
| 技术故障排查 | [TUN 排障](cases/network-troubleshooting.md) | 系统代理未解决问题后如何调整，结果能支持什么判断 | 经历整理 |
| AI 工具配置 | [服务路由记录](../records/2026-05-08-ai-service-routing-workflow.md) | 接口路径与客户端配置不匹配，修正后的请求结果 | 真实摘录 |
| 云部署与维护 | [PaySys](cases/ai-tooling-paysys.md) | 自托管部署、访问管理、审计与恢复流程 | 经历整理 |
| 多设备协作 | [同步与补漏](cases/worklog-sync-review.md) | 网络回退、错峰同步、跨日期回查和补录 | 真实摘录与经历整理 |
| Excel 自动化 | [表格生成与桌面排障](../records/2026-06-10-spreadsheet-automation-desktop-rebuild.md) | 从源数据重生成、检查公式和核对汇总 | 真实摘录 |
| 浏览器自动化 | [调试与数据导出](cases/browser-automation-export.md) | 页面闪退、准备顺序、会话与结构化输出 | 经历整理 |
| 扩展开发 | [界面分隔扩展](cases/shared-workspace-extension.md) | 页面状态、存储、通信，以及界面分隔的边界 | 经历整理 |
| 文字问题报告 | [Apple 使用观察](cases/apple-usability.md) | 观察现象、使用影响和仍待补充的复现条件 | 使用观察 |
| 交付检查 | [双语文档记录](../records/2026-07-01-document-automation-resume-delivery.md) | 格式保留、PDF 渲染、照片和打印链接检查 | 真实摘录 |

## 可以直接审阅的实现

| 文件 | 实现内容 | 不承担的工作 |
| --- | --- | --- |
| [PowerShell 检查脚本](../scripts/check-public-worklogs.ps1) | 对纳入扫描的文本应用常见敏感模式规则，输出位置与规则名 | 不核验业务真实性，也不是完整的数据泄露检测系统 |
| [GitHub Actions](../.github/workflows/check.yml) | 在 push 与 pull request 时运行脚本 | 不测试 PaySys、浏览器扩展或私人同步任务 |
| [日志模板](../TEMPLATE.md) | 提供目标、处理过程、验证、问题和后续行动字段 | 不自动采集真实任务 |
| [工作方法](WORKLOG-METHOD.md) | 说明同步、每周回查、补漏和过滤规则 | 不包含各设备的可执行调度配置 |

## 继续核验时需要什么

- 客户规模、月度数据量需要对应时期的统计口径与脱敏汇总，不能从项目文档数量推算。
- 私有项目的实现能力需要对应源码或可展示的演示；当前案例文字不替代代码审阅。
- 历史验证摘要不表示今天重新运行过相关系统。
- Apple 观察需要补充系统版本、功能名称和复现条件，才能形成完整缺陷报告。
- 机器学习训练、原生移动端开发、实验室设备管理和供应链 BOM 管理不在当前材料的证明范围内。

## English Guide

Use the first table to select a concrete record or case. Dated excerpts preserve historical work and verification summaries; experience cases organize previously reported work. The second table links directly inspectable repository files and states their scope. Business metrics, private project implementations, and current system behavior require their own supporting material.
