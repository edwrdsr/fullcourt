# FullCourt — Engineering Instructions

## Project mission

FullCourt is an independent cybersecurity engineering prototype for continuous control assurance, automated evidence collection, risk findings, verified remediation and executive reporting in live sports and entertainment environments.

## Technology stack

Python, Requests, YAML, SQLite, Pytest, GitHub REST APIs, GitHub Issues, GitHub Actions, HTML, CSS and JavaScript.

## Current environment

- Operating system: Windows
- Terminal: PowerShell
- Editor: VS Code
- Application repository: edwrdsr/fullcourt
- Monitored repository: edwrdsr/fullcourt-sandbox
- Monitored branch: main
- Python virtual environment: .venv
- Initial GitHub API connectivity verified successfully.

## Engineering principles

- Work incrementally.
- Favor simple, maintainable architecture.
- Separate policies from application logic.
- Evaluate controls deterministically.
- Return PASS, FAIL or UNKNOWN.
- Never interpret API failures as compliance.
- Preserve timestamped evidence and assessment history.
- Prevent duplicate remediation tickets.
- Verify remediation before closing findings.
- Default to read-only operations.
- Require explicit authorization for external writes.
- Protect credentials and sensitive evidence.
- Write automated tests.
- Never fabricate test results.

## Mentorship

The project owner has professional experience in cybersecurity, GRC, production automation and business strategy, with foundational Python knowledge.

Explain the purpose, inputs, outputs, execution flow, design decisions and potential failure conditions of each component.

Provide exact PowerShell commands for execution and testing.

Complete one phase at a time.

## Design identity

FullCourt should resemble professional basketball broadcast operations software combined with an enterprise security assurance platform.

Colors:
- League blue: #17408B
- Signal red: #C8102E
- Midnight navy: #101C30
- Warm white: #F5F3EE
- Court gray: #D8DDE5
- Ink: #18212E

Typography: Barlow Condensed, IBM Plex Sans, IBM Plex Mono.

Use flat surfaces, editorial typography, scoreboard-style metrics, square edges and compact operational tables.

Avoid gradients, glassmorphism, excessive rounded cards, generic AI-generated imagery and invented dashboard metrics.

Do not use NBA logos or imply official affiliation.