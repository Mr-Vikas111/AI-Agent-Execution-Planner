---
description: Prompt templates for security reviews and audits.
applyTo: "**"
---

# Security Prompt Templates

## OWASP Security Review
```
Review the following code for OWASP Top 10 vulnerabilities.
For each finding provide:
- Vulnerability type (OWASP category)
- Severity: Critical | High | Medium | Low
- File and line number
- Description
- Recommended fix with code example
```

## Auth Review
```
Review the authentication/authorization implementation in [FILE/MODULE].
Check for: broken auth, insecure tokens, missing RBAC, session issues.
```

## Dependency Audit
```
Audit the dependency list in [requirements.txt|package.json] for known CVEs.
Output a table: package, version, CVE ID, severity, fix version.
```
