# Security Policy

## Supported Versions

| Version | Supported          |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |
| < 0.1   | :x:                |

Only the latest minor release receives security patches.

## Reporting a Vulnerability

**Please do NOT open a public issue for security vulnerabilities.**

Instead, report them privately via:

- **Email**: security@your-domain.com (or your-email@example.com)
- **GitHub Security Advisories**: [Report a vulnerability](https://github.com/your-username/your-package-name/security/advisories/new)

### What to Include

1. **Description** of the vulnerability
2. **Steps to reproduce** or proof-of-concept
3. **Impact** assessment (what an attacker could achieve)
4. **Affected versions** (if known)
5. **Suggested fix** (if any)

## Response Timeline

| Stage | Target |
|-------|--------|
| **Acknowledgment** | Within 48 hours |
| **Initial Assessment** | Within 5 business days |
| **Fix Development** | Within 30 days (critical: 7 days) |
| **Release & Disclosure** | Coordinated with reporter |

## Disclosure Policy

- We follow **coordinated disclosure**: details are shared only after a fix is released
- Credit is given to reporters (unless anonymity is requested)
- CVEs are requested for qualifying vulnerabilities

## Security Best Practices for Users

- Always install from PyPI: `pip install your-package-name`
- Verify package hashes: `pip install --require-hashes -r requirements.txt`
- Keep dependencies updated: run `pip-audit` regularly
- Pin versions in production: `your-package-name==0.1.2`

## Security Tooling in CI

This project runs automated security checks on every push:

- **pip-audit**: Scans dependencies for known vulnerabilities (GHSA, CVE)
- **bandit**: Static analysis for common Python security issues
- **Dependabot**: Weekly automated dependency updates with security alerts

See [.github/workflows/ci.yml](.github/workflows/ci.yml) for implementation details.