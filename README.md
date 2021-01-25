# AI Log Analyzer

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python) ![License](https://img.shields.io/badge/License-MIT-green)

> **Day 003 of 365 AI Projects** — Turn cryptic log files into actionable insights.

## About

**AI Log Analyzer** parses any structured log file, groups entries by severity level, and feeds a concise summary to GPT-4o-mini for expert root-cause analysis and a step-by-step remediation plan.

## Features

- 📊 **Auto-parsing** of standard log formats (timestamp + level + message)
- 🤖 **AI root-cause analysis** — executive summary, causes, and fix steps
- 🔴 **Severity rating** — LOW / MEDIUM / HIGH / CRITICAL overall assessment
- 💾 **Optional report export** to a text file

## Setup

```bash
pip install -r requirements.txt
export OPENAI_API_KEY="sk-..."
```

## Usage

```bash
# Full analysis
python src/log_analyzer.py /var/log/app.log

# Stats only (no AI call)
python src/log_analyzer.py /var/log/app.log --no-ai

# Save report
python src/log_analyzer.py app.log --output report.md
```

## License

MIT
