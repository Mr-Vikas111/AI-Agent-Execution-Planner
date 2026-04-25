# Base Skill

This file defines shared conventions for all skills in this repository.

## Skill Structure
Each skill folder must contain:
- `SKILL.md` — skill description, inputs, outputs, and step-by-step workflow
- Optionally: `templates/` for code/config templates
- Optionally: `examples/` for reference implementations

## Skill Invocation
Skills are invoked by agents when the task matches the skill's domain.
The agent reads `SKILL.md` before executing any steps.

## Output Requirements
- All generated files must conform to the relevant `instructions/*.instructions.md`
- Generated code must include co-located tests
- Skills must validate their own output before returning

## Quality Gates
1. No hardcoded secrets
2. All inputs validated
3. Tests pass (`run_tests.py`)
4. Security review passed for auth/data-handling skills
