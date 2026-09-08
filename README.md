# Engineering Worklogs | 工程实践与工作记录

钱程 · [GitHub github.com/suyehanzi](https://github.com/suyehanzi) · [English](README.en.md)

我独立开展客户技术支持与工具配置服务，也在工作中编写程序处理 Excel 数据、搭建自动化流程。这里整理实际工作中的问题、处理步骤、结果和复盘，重点展示 **项目与客户运行、技术故障排查、AI 工具配置与交付** 三个方向。

## 先看这三段经历

| 方向 | 具体做过什么 | 阅读入口 |
| --- | --- | --- |
| 项目与客户运行 | 以个人工作室形式一人维护 50+ 客户，累计服务数百名客户，承担需求整理、配置交付和售后处理 | [客户服务与交付过程](docs/cases/customer-operations.md) |
| 技术故障排查 | 排查指纹浏览器在系统代理下仍无法访问的问题，在该客户环境启用 TUN 模式后恢复访问 | [从访问失败到恢复的排查过程](docs/cases/network-troubleshooting.md) |
| AI 工具配置与交付 | 配置服务接入与使用流程，搭建 PaySys 自托管管理系统，完成云服务器部署和后台管理 | [工具配置与 PaySys 部署实践](docs/cases/ai-tooling-paysys.md) |

服务规模来自此前经历说明，是历史自述口径；客户台账未公开，不代表当前实时规模。AI 辅助用于部分实现与文档整理，需求判断、配置检查和交付验收结合实际结果完成。

## 其他具体实践

| 经历 | 关键问题与处理 | 详细记录 |
| --- | --- | --- |
| 多设备工作日志 | 云电脑、Windows 和 Mac 通过 GitHub 错峰同步；每周核查当周记录，补回遗漏任务并过滤无关记录 | [同步与每周补漏](docs/cases/worklog-sync-review.md) |
| 浏览器自动化 | 处理开发者工具闪退、控制台输入不稳定的问题；另外整理会话请求、JSON 数据和 Markdown / Word 导出流程 | [浏览器排障与数据导出](docs/cases/browser-automation-export.md) |
| 浏览器扩展 | 为共享使用场景制作聊天记录界面分隔扩展，涉及 Manifest V3、DOM 监听、扩展存储与消息通信 | [扩展实践与作用范围](docs/cases/shared-workspace-extension.md) |
| Excel 与工作流 | 使用自编程序每月处理上万条 Excel 数据并自动分类；协助同事建立资料流转与内容整理流程 | [相关的表格生成记录](records/2026-06-10-spreadsheet-automation-desktop-rebuild.md) |
| Apple 使用体验 | 重度使用 macOS、iPhone 和 iPad，观察到字幕卡死、字幕样式和通话打字卡顿等问题 | [使用观察与复现信息](docs/cases/apple-usability.md) |

表格生成记录展示一次具体任务；每月数据量来自工作经历说明，二者不作为同一项测量结果。Apple 页面保留使用观察，系统版本和复现条件仍需补充。

## 真实记录入口

[完整记录索引](records/README.md) · [能力与材料对应表](docs/EVIDENCE-MAP.md) · [全部案例](docs/CASE-STUDIES.md)

以下材料保留了日期和处理过程，可以直接阅读：

- [2026-05-08 服务接入失败排查与客户使用流程](records/2026-05-08-ai-service-routing-workflow.md)
- [2026-05-11 新设备接入 GitHub 与网络问题处理](records/2026-05-11-cross-device-github-sync.md)
- [2026-06 多设备记录回查与遗漏补齐](docs/examples/2026-06-multi-machine-backfill-review.md)
- [2026-06-10 Excel 脚本生成与 macOS 启动环境排障](records/2026-06-10-spreadsheet-automation-desktop-rebuild.md)
- [2026-05-24 远程清理与浏览器启动阶段的自动化失败](records/2026-05-24-remote-cleanup-automation-record.md)

| 材料类型 | 可以看到什么 | 证据范围 |
| --- | --- | --- |
| 真实日志摘录 | 日期、处理顺序、当时记录的结果与后续行动 | 从私人日志脱敏整理，原始业务数据不公开 |
| 经历整理 | 背景、个人承担的工作、技术思路与结果 | 综合此前经历说明，不额外编造日期或测试结果 |
| 仓库文件 | 模板、PowerShell 脚本和 GitHub Actions 配置 | 可以直接审阅代码；自动检查不等于验证历史项目或业务指标 |

`docs/examples/` 中有两篇标明来源的真实摘录，其余是格式示例；[目录说明](docs/examples/README.md)逐项区分。

## 工作记录方法

日常保留任务背景、关键处理、验证结果和待办；跨设备同步前后检查差异；每周集中核查当周记录，将遗漏任务补到原发生日期，并过滤没有业务意义的工具自修复和重复记录。

[详细方法与完成标准](docs/WORKLOG-METHOD.md) · [工作日志模板](TEMPLATE.md) · [公开资料规则](docs/POLICY.md)

## 检查与维护

在仓库根目录使用 PowerShell 运行已有检查脚本：

```powershell
pwsh ./scripts/check-public-worklogs.ps1
```

Windows PowerShell 也可运行：

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\check-public-worklogs.ps1
```

[GitHub Actions](https://github.com/suyehanzi/engineering-worklogs/actions/workflows/check.yml) 在 push 和 pull request 时执行检查。脚本检查常见敏感模式，只报告文件、行号和规则名；它有明确的扫描范围和排除项，发布前仍需人工复核内容。

## 沟通说明

由于本人为聋人，希望面试和工作沟通使用书面问题、共享文档、文字问答和异步补充。我通过文档、代码与结构化记录说明问题和推进协作。

## License

MIT
