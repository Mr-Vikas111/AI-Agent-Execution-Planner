# Contributing

Thank you for contributing to this project!

## Workflow

1. **Fork** the repository and create a feature branch off `main`:
   ```
   git checkout -b feat/<ticket>-<short-description>
   ```
2. Make your changes following the coding standards in `.github/instructions/coding-standards.instructions.md`
3. Write or update tests to cover your changes
4. Run the test suite locally: `pytest tests/ --cov=app`
5. Open a pull request against `main`

## Commit Messages
Use [Conventional Commits](https://www.conventionalcommits.org/):
```
feat(auth): add JWT refresh endpoint
fix(users): handle null email on registration
docs(onboarding): update bootstrap instructions
```

## Pull Request Checklist
- [ ] Tests pass (`pytest tests/`)
- [ ] No new linting errors (`ruff check .`)
- [ ] No secrets or credentials in code
- [ ] Security implications considered
- [ ] Relevant documentation updated

## Code Review
- The AI security-agent automatically reviews PRs for OWASP issues
- At least one human reviewer must approve before merging
- PRs targeting `main` require passing CI

## Questions?
Open a GitHub Discussion or reach out in the team Slack channel.
