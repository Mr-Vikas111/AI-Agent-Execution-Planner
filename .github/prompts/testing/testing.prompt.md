---
description: Prompt templates for test generation tasks.
applyTo: "**/tests/**"
---

# Testing Prompt Templates

## Generate pytest Tests
```
Generate pytest tests for [MODULE/FUNCTION].
Cover: happy path, edge cases, error cases.
Use fixtures for setup/teardown.
Mock external services and I/O.
Target 100% branch coverage for the tested unit.
```

## Generate Vitest Component Tests
```
Generate Vitest tests for the React component [ComponentName].
Test: render output, user interactions, prop variations, error states.
Use @testing-library/react.
```

## Generate Integration Test
```
Generate an integration test for the [FEATURE] flow.
Steps: [numbered steps]
Assert: [expected outcomes]
Use pytest with httpx AsyncClient for FastAPI.
```
