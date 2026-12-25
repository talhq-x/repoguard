# SecGate

A lightweight Python DevSecOps security scanner for detecting leaked secrets, insecure defaults, vulnerable dependencies, and misconfigurations before code is pushed.

> **Status:** Active Development (`v0.3.0`)

## Current Features (v0.3.0)
- Basic secret pattern detection (OpenAI, AWS, GitHub tokens)
- Insecure configuration check (`DEBUG = True`)
- Exact line numbers and total findings summary
- Scan any target file from the command line
- Clean error handling for missing or unreadable files
- Modular `scan_file()` function for reusable file scanning

## Roadmap
- [x] Single-file secret & debug check (`v0.1.0`)
- [x] Line numbers, findings counter & CLI file argument (`v0.2.0`)
- [x] Error handling for missing or unreadable files (`v0.2.1`)
- [x] Modular file scanning function (`v0.3.0`)
- [ ] Structured rule engine (clean rules list)
- [ ] Recursive directory scanning
- [ ] Regex & entropy-based secret detection
- [ ] Dockerfile security checks
- [ ] Dependency CVE scanning via OSV.dev API
- [ ] CLI interface (`argparse`) & GitHub Actions CI/CD gate

## Quick Start
```bash
python scanner.py samples/vulnerable_app.py
```