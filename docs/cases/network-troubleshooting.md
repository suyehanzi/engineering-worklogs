# 指纹浏览器与系统代理排障

[案例目录](../CASE-STUDIES.md) · [客户服务经历](customer-operations.md)

## 问题现象

客户的指纹浏览器无法正常使用，配置系统代理后仍不能访问目标服务。需要确认问题发生在哪个环节，找到能在客户实际环境中恢复访问的配置。

本页整理一次远程支持经历。原始抓包、客户截图和完整设置未公开，未保留的诊断细节不补写为已完成操作。

## 已知处理过程

1. 从客户实际遇到的浏览器访问失败开始排查。
2. 确认系统代理设置未解决该环境的访问问题。
3. 调整网络接管方式，在该环境启用 TUN 模式。
4. 观察到访问恢复，将有效处理路径整理为客户可执行的说明。

## 判断依据

“系统代理已经设置”不足以说明应用的实际请求一定经过预期路径。排查需要区分配置本身、应用是否使用配置和路由行为。本次直接观察到的是切换模式后恢复访问，没有保留足以确认协议、DNS 或进程级根因的公开材料。

| 已知事实 | 可以得出的判断 | 不能据此断定 |
| --- | --- | --- |
| 系统代理下访问仍失败 | 当时设置没有解决该应用的问题 | 一定是账号或服务端故障 |
| 启用 TUN 后访问恢复 | 更换接管方式在该环境有效 | 所有浏览器故障都需要 TUN |
| 有可执行的处理说明 | 有效步骤可供相似问题复查 | 所有系统和网络都已测试 |

## 后续同类问题的检查顺序

以下是根据经历整理的参考，不表示本次逐项执行了这些测试。

1. 记录失败操作和错误现象，确认是否只有特定浏览器受影响。
2. 核对浏览器、系统和代理工具之间的配置关系。
3. 一次调整一个相关设置，回到原失败操作观察变化。
4. 恢复访问后复查常用功能，确认没有引入新的使用问题。
5. 写明适用环境和必要设置，将仍未确认的根因单独记录。

## 相关材料

[2026-05-08 的服务路由记录](../../records/2026-05-08-ai-service-routing-workflow.md)涉及另一组接入路径和网络配置任务，可补充阅读，不作为本次 TUN 案例的原始日志。

## English Summary

A customer's fingerprint browser remained unable to access a service with the system proxy configured. Enabling TUN mode restored access in that environment. The experience supports practical route-mode troubleshooting; the published material does not establish a protocol-level root cause or show cross-environment testing.
