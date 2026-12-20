# RepoGuard

A lightweight Python DevSecOps security scanner for detecting leaked secrets, insecure defaults, vulnerable dependencies, and misconfigurations before code is pushed.

> **Status:** Active Development (`v0.1.0`)

## Current Features (v0.1.0)
- Basic secret pattern detection (OpenAI, AWS, GitHub tokens)
- Insecure configuration check (`DEBUG = True`)

## Roadmap
- [x] Single-file secret & debug check (`v0.1.0`)
- [ ] Recursive directory scanning & line numbers
- [ ] Regex & entropy-based secret detection
- [ ] Dockerfile security checks
- [ ] Dependency CVE scanning via OSV.dev API
- [ ] CLI interface (`argparse`) & GitHub Actions CI/CD gate

## Quick Start
```bash
python scanner.py
```