# Engineering Worklogs

Qian Cheng · [github.com/suyehanzi](https://github.com/suyehanzi) · [中文](README.md)

Practical records of customer support, workflow automation, and AI tool configuration. I organize problems into written requirements, diagnostic steps, delivery checks, and follow-up notes. This repository contains sanitized historical worklog excerpts and experience summaries.

## Selected Experience

| Area | Concrete experience | Read more |
| --- | --- | --- |
| Customer operations | Operated a solo service studio, maintaining 50+ customers and serving hundreds cumulatively across technical support and tool configuration | [Customer operations](docs/cases/customer-operations.md) |
| Technical troubleshooting | Investigated a fingerprint-browser access failure that persisted with a system proxy; enabling TUN mode restored access in that environment | [Network troubleshooting](docs/cases/network-troubleshooting.md) |
| AI tooling and deployment | Configured service access and customer workflows; built and deployed the self-hosted PaySys management system on a cloud server | [Tool configuration and PaySys](docs/cases/ai-tooling-paysys.md) |
| Multi-device collaboration | Used GitHub for staggered synchronization across cloud, Windows, and Mac environments; weekly reviews recovered missed entries | [Sync and weekly review](docs/cases/worklog-sync-review.md) |
| Browser automation | Investigated unstable developer tools and setup steps; separate export work covered browser sessions, JSON, Markdown, and Word documents | [Browser automation and export](docs/cases/browser-automation-export.md) |
| Browser extensions | Built a chat-history interface separation extension using Manifest V3, DOM observation, storage, and message passing | [Extension scope](docs/cases/shared-workspace-extension.md) |
| Structured data | Used self-written programs to process over 10,000 Excel rows per month in work experience; a dated record illustrates a separate generation task | [Spreadsheet record](records/2026-06-10-spreadsheet-automation-desktop-rebuild.md) |
| Apple usability | Observed caption freezes, caption presentation issues, and typing lag during calls through heavy macOS, iPhone, and iPad use | [Usability observations](docs/cases/apple-usability.md) |

Customer counts and monthly row volume are historical, self-reported experience figures. Production datasets are not published here. Some implementation and documentation used AI assistance; delivery decisions depend on observed results.

## Dated Records

The original dated excerpts are in English. Detailed case pages add Chinese explanations and a short English summary.

- [2026-04-24 Public release cleanup and a mobile admin workflow](records/2026-04-24-public-release-cleanup.md)
- [2026-05-08 Service routing and customer workflow](records/2026-05-08-ai-service-routing-workflow.md)
- [2026-05-11 GitHub access and new-machine setup](records/2026-05-11-cross-device-github-sync.md)
- [2026-05-24 Remote cleanup and a failed scheduled task](records/2026-05-24-remote-cleanup-automation-record.md)
- [2026-06 Multi-machine backfill review](docs/examples/2026-06-multi-machine-backfill-review.md)
- [2026-06-10 Spreadsheet generation and macOS GUI environment repair](records/2026-06-10-spreadsheet-automation-desktop-rebuild.md)
- [2026-07-01 Spreadsheet processing and bilingual PDF delivery](records/2026-07-01-document-automation-resume-delivery.md)

[Full record index](records/README.md) · [Evidence map](docs/EVIDENCE-MAP.md) · [Case index](docs/CASE-STUDIES.md)

## What Can Be Reviewed

- Dated excerpts retain the task sequence and historical verification summaries. Original private logs and system outputs are not published.
- Case studies organize previously described experience. They do not supply independent proof of business metrics or newly performed tests.
- The [template](TEMPLATE.md), [PowerShell checker](scripts/check-public-worklogs.ps1), and [workflow configuration](.github/workflows/check.yml) can be inspected directly.
- The [example directory index](docs/examples/README.md) distinguishes two historical excerpts from three synthetic format examples.

The extension case describes interface separation, not server-side authorization. Apple notes are user observations with reproduction details still to be collected. ML research, model training, and native mobile development are not claimed by these records.

## Worklog Method

Capture goals, meaningful changes, checks, and follow-ups. Synchronize through GitHub at staggered times. Review the week for missed tasks and duplicates, backfill supported work to its original date, and filter unrelated maintenance noise.

[Detailed method](docs/WORKLOG-METHOD.md) · [Public sharing policy](docs/POLICY.md)

## Run The Checker

From the repository root with PowerShell installed:

```powershell
pwsh ./scripts/check-public-worklogs.ps1
```

[GitHub Actions](https://github.com/suyehanzi/engineering-worklogs/actions/workflows/check.yml) runs the same check on pushes and pull requests. It reports paths, line numbers, and rule names without printing matched text. Pattern checks have exclusions and do not validate historical project outcomes.

## Communication

I am Deaf and hope to use written questions, shared documents, text Q&A, and asynchronous follow-up for interviews and work.

## License

MIT
