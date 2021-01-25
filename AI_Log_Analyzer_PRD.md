# Product Requirements Document (PRD)

**Project Title:** Day 003 - AI Log Analyzer
**Category:** Python - AI-Assisted OS & File Automation
**Target Audience:** DevOps, System Administrators, Backend Developers.

## 1. Executive Summary & Objective
The "AI Log Analyzer" addresses the pain of manually parsing through thousands of lines of server or application logs to find the root cause of a crash. This script ingests a `.log` file, chunks it, and uses the OpenAI API (via `AI_Core_Utilities`) to summarize the errors, extract stack traces, and provide actionable fixes in plain English. 

## 2. Core Features & Capabilities
- **Regex Pre-Filtering:** Before sending data to the LLM, the script uses Regex to extract only lines containing `ERROR`, `FATAL`, `EXCEPTION`, or `WARN` to save API tokens.
- **Root Cause Analysis:** The AI summarizes the extracted errors and proposes potential fixes or points to the exact failing module.
- **Multi-Format Support:** Can parse generic text logs, Nginx access/error logs, and structured JSON logs.
- **Output Generation:** Saves the analysis report as a structured Markdown file (`analysis_report.md`).

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Functional with Decorators (to measure execution time of parsing).
- **Argument Parsing:** Use standard `sys.argv` for a minimalist, raw scripting feel (varying from `argparse` and `click`).
- **Dependencies:** `python-dotenv`, `openai`, `tqdm` (for progress bars).

### 3.1 Required Directory Structure
```text
Day_003_AI_Log_Analyzer/
├── Day_003_AI_Log_Analyzer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── parser.py
│   └── ai_analyzer.py
└── tests/
    ├── __init__.py
    └── test_parser.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Minimalist/Terminal" style. Headings: `Description`, `Quick Start`, `Example Output`.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Project init: AI Log Analyzer`.
  - **Commit 2:** Message: `Add regex parsing for standard log formats`.
  - **Commit 3:** Message: `Integrate AI_Core_Utilities for error summarization`.

## 5. Security & Edge Cases
- **Token Limits:** Large log files could exceed context windows. The script MUST limit the AI payload to the last 50 error lines.
- **PII Scrubbing:** Ensure IP addresses and emails are masked in the logs before being sent to the OpenAI API to prevent accidental data leaks.
