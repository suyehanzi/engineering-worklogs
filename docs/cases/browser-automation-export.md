# 浏览器调试与结构化数据导出

[案例目录](../CASE-STUDIES.md) · [首页](../../README.md)

## 开发者工具无法稳定使用

在一次招聘类网页自动化实践中，打开开发者工具会出现闪退，难以持续查看页面状态。查阅多个 GitHub 项目后，找到并部署调试辅助方案，使页面能够保持可用。

第一个问题缓解后，目标页控制台仍持续闪烁，输入不稳定，准备步骤无法完成。随后调整顺序，先在另一个稳定页面完成必要准备，再返回目标页面继续处理，最终建立后续自动化任务。

## 关键处理顺序

| 遇到的情况 | 实际处理 | 经历中报告的结果 |
| --- | --- | --- |
| 打开开发者工具后闪退 | 检索、部署并运行开源调试辅助方案 | 页面不再立即闪退 |
| 控制台闪烁，无法稳定输入 | 将准备步骤前置到其他稳定页面 | 目标流程得以继续 |
| 手工准备难以重复 | 整理顺序并建立自动化任务 | 形成后续任务流程 |

这段经历体现问题拆分和操作顺序调整。公开材料没有保留工具名称、脚本包和原始录像，不能据此判断方案在当前页面版本是否仍有效。

## QBankCrawler 数据导出实践

此前另有 QBankCrawler 项目经历，围绕 Playwright、请求处理和文档导出展开：

- 处理登录会话、页面访问和数据读取。
- 捕获并分析网络请求，整理与当前会话相关的请求流程。
- 将网页数据整理为结构化 JSON。
- 支持后续 Markdown 与 Word/docx 文档导出。

招聘网页排障与 QBankCrawler 是两段相关实践。现有材料未确认属于同一系统或同一次交付，因此分开描述。

## 导出结果的复查要点

以下是根据任务整理的复查参考，不作为已执行测试报告：

- 会话失效时能否识别失败，而非输出看似成功的空文件。
- JSON 字段与来源内容是否对应，空值和缺失字段是否保留含义。
- 导出是否保持条目顺序、标题层级和中文内容。
- 中途失败能否记录到具体阶段，方便下次继续排查。

## 材料范围

本页保留此前经历中的现象、处理思路和结果说明。仓库未附抓取代码、原始页面数据或性能报告，也不额外声称处理规模和成功率。

## English Summary

Investigated developer-tools crashes, deployed an open-source helper, and moved preparation to a stable page when the target console remained unusable. Separately, QBankCrawler covers Playwright sessions, request inspection, JSON, and Markdown / Word export. The two experiences are kept separate because the available material does not establish a single shared implementation.
