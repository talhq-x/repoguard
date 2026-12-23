# SecGate

A lightweight Python DevSecOps security scanner for detecting leaked secrets, insecure defaults, vulnerable dependencies, and misconfigurations before code is pushed.

> **Status:** Active Development (`v0.2.0`)

## Current Features (v0.2.0)
- Basic secret pattern detection (OpenAI, AWS, GitHub tokens)
- Insecure configuration check (`DEBUG = True`)
- Exact line numbers and total findings summary
- Scan any target file from the command line

## Roadmap
- [x] Single-file secret & debug check (`v0.1.0`)
- [x] Line numbers, findings counter & CLI file argument (`v0.2.0`)
- [ ] Error handling & modular functions
- [ ] Recursive directory scanning
- [ ] Regex & entropy-based secret detection
- [ ] Dockerfile security checks
- [ ] Dependency CVE scanning via OSV.dev API
- [ ] CLI interface (`argparse`) & GitHub Actions CI/CD gate

## Quick Start
```bash
python scanner.py samples/vulnerable_app.py
```