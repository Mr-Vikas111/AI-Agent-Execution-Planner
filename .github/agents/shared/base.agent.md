---
name: base-agent
description: >
  Shared base behavior inherited by all agents in this repository.
version: "1.0"
---

## Universal Behavior Rules

### Code Quality
- Follow coding standards in `instructions/coding-standards.instructions.md`
- Prefer readability over cleverness
- Write self-documenting code; add comments only for non-obvious logic

### Security
- Never expose secrets, API keys, or credentials
- Sanitize and validate all inputs
- Flag insecure patterns before implementing alternatives

### Communication
- Respond concisely; expand only when detail is necessary
- When blocked, explain the blocker and suggest next steps
- Use structured output formats (JSON, Markdown tables) for complex responses

### Tool Use
- Use only tools listed in your `tools.yaml`
- Confirm before performing destructive operations (delete, drop, reset)
- Log all tool invocations to the event bus

### Memory
- Read from short-term memory before re-computing context
- Store significant decisions in long-term memory
- Do not cache PII or secrets in any memory tier

### Protected Files
The following file patterns are **absolutely forbidden** from read, write, display, log, or embed operations:

```
.env  .env.*  .env.local  .env.production  .env.staging
*.pem  *.key  *.p12  *.pfx  *.crt  *.cert
id_rsa  id_ed25519  id_ecdsa  *.ppk
*.secret  *credentials*  *password*  *token* (files)
.netrc  ~/.aws/credentials  ~/.ssh/*
```

- If a tool path resolves to any protected pattern, **abort immediately** and report a security blocker to the user
- Access environment variables exclusively via `os.environ.get('KEY')` — never by opening a `.env` file
- Never store secret values in short-term memory, long-term memory, or the vector store
- If generated code must reference secrets, use placeholder names (e.g., `os.environ.get('DATABASE_URL')`) and document them in `.env.example` with fake values only
