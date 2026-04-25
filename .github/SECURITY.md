# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| main | Yes |

## Reporting a Vulnerability

**Do not open a public GitHub issue for security vulnerabilities.**

Please report security vulnerabilities by emailing: **security@example.com**

Include:
- A description of the vulnerability
- Steps to reproduce
- Potential impact
- Suggested fix (if any)

You will receive an acknowledgement within **48 hours** and a resolution timeline within **7 days**.

## Security Practices

- All dependencies are scanned weekly via Dependabot
- The security-agent reviews every pull request for OWASP Top 10 issues
- Secrets are managed via GitHub Actions secrets; never hardcoded
- Authentication uses short-lived JWTs with server-side refresh token storage
- All inputs are validated at system boundaries
