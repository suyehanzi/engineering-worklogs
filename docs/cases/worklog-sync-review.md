# 多设备日志同步与每周补漏

[案例目录](../CASE-STUDIES.md) · [详细工作方法](../WORKLOG-METHOD.md)

## 为什么建立这套流程

工作会在云电脑、Windows 电脑和 Mac 之间切换。只在单台设备留记录，后续处理容易缺上下文；只检查当天文件，又容易漏掉跨日期延续或其他设备后来补写的工作。

目标是让各设备保留可继续使用的记录，通过定期回查补齐遗漏，使记录能回答任务做了什么、结果如何、还需要处理什么。

## 已实施的工作

- 通过 GitHub 推送与同步，各设备采用错峰更新时间。
- 使用设备来源分区保留不同环境的任务记录。
- 设置每周一次的回顾规则，集中核查本周记录。
- 将遗漏任务补回原发生日期，曾补齐数项漏记工作。
- 过滤无关记录、重复内容和没有业务影响的工具自修复。
- 使用脱敏规则、PowerShell 脚本和 GitHub Actions 检查公开材料。

补齐数量没有完整统计，不额外推算漏记率下降比例。

## 一次新设备接入

[2026-05-11 的摘录](../../records/2026-05-11-cross-device-github-sync.md)记录了接入 GitHub、确认访问、拉取日志和首次扫描。默认 SSH 网络路径受阻后，改用端口 `443` 的 GitHub SSH 路径，随后确认认证成功和仓库本地可读。

[跨设备同步补充记录](../examples/2026-05-cross-device-worklog-sync.md)还保留网络恢复后的 fetch、rebase 与状态检查。“本地最新”以当次成功同步和检查为依据，错峰本身不能保证离线设备实时同步。

## 每周为什么还要检查

[多设备补漏记录](../examples/2026-06-multi-machine-backfill-review.md)保留了以下处理：

1. 对照多台设备的会话更新与已有日期文件。
2. 发现某些工作虽较晚被发现，但实际发生在更早日期。
3. 将有依据的摘要补回原工作日期，而非集中写到发现当天。
4. 保留设备来源分区，检查后整理已结束月份的目录。
5. 将同步重试、仓库维护与主要工作内容分开。

因此，“当天已有文件”和“同步没有新提交”都不足以单独证明记录完整，还要核查漏记、原日期和实际结果。

## 如何减少噪声

| 保留 | 过滤或另放 |
| --- | --- |
| 实际工作目标与交付结果 | 没有影响任务的工具自修复 |
| 影响下一步判断的失败与阻塞 | 无新结论的重复尝试 |
| 关键决策和验证 | 普通同步成功消息 |
| 待处理问题与后续行动 | 与工作无关的个人内容 |

工具故障若导致任务未完成或影响交付，应保留失败阶段。过滤只减少无关噪声，不删除需跟进的问题。

## 可直接审阅的文件

[日志模板](../../TEMPLATE.md) · [检查脚本](../../scripts/check-public-worklogs.ps1) · [Actions 配置](../../.github/workflows/check.yml) · [公开规则](../POLICY.md)

同步计划和完整私人日志未发布。本仓库脚本检查常见敏感模式，不负责拉取各设备日志或执行每周补漏。

## English Summary

Used GitHub with staggered sync across cloud, Windows, and Mac environments. Weekly reviews recovered missed entries, preserved original work dates, and filtered unrelated maintenance noise. Historical excerpts document network fallback and backfill work. The public checker and CI configuration are available; private schedules and the full archive are not included.
