# Testing Guide

## Overview

This project uses `pytest` for testing and `pytest-cov` for code coverage.

Current testing goals:

* Verify business logic correctness.
* Prevent regressions during refactoring.
* Ensure agents, providers, and tools work together correctly.
* Keep the architecture scalable as new agents are added.

---

# Test Structure

```text
tests/
├── fixtures/
├── integration/
├── unit/
├── conftest.py
└── __init__.py
```

---

# Unit Tests

Unit tests verify a single class or function in isolation.

Dependencies such as LLM providers are replaced with fakes or mocks.

## tests/unit/tools/request/test_body.py

Purpose:

Test request body parsing and analysis utilities.

Functions tested:

* parse_request_body()
* describe_request_body()

Scenarios:

✓ Valid JSON body

```json
{
  "email": "user@example.com"
}
```

✓ JavaScript-like object

```js
{
  email: "user@example.com"
}
```

✓ Empty body

```text
""
```

✓ Invalid JSON

```text
"{"
```

✓ Nested objects

```json
{
  "user": {
    "email": "user@example.com"
  }
}
```

✓ Arrays

```json
{
  "roles": ["admin", "user"]
}
```

Reason:

The Test Case Agent relies on these tools to understand request structures before generating test cases.

A parsing bug here may generate incorrect test cases.

---

## tests/unit/agents/testcase/test_testcase_agent.py

Purpose:

Test the TestCaseAgent in isolation.

External LLM calls are replaced by FakeProvider.

Scenarios:

✓ Parse valid model output

✓ Normalize test case names

Example:

Before:

```text
Positive Case - valid login
```

After:

```text
valid login
```

✓ Inject tools correctly

✓ Inject tool registry correctly

✓ Use JSON response format

✓ Handle empty responses

✓ Handle invalid JSON responses

✓ Handle provider exceptions

Reason:

This is the core business logic of the application.

Most regressions are likely to occur in this layer.

---

## tests/unit/providers/test_base_provider.py

Purpose:

Ensure provider abstractions are correctly designed.

Scenarios:

✓ Base provider is abstract

✓ Cannot instantiate BaseLLMProvider directly

Reason:

Prevents incorrect provider implementations.

Ensures OpenAI, Ollama, Gemini, and Claude providers follow the same contract.

---

# Integration Tests

Integration tests verify multiple modules working together.

---

## tests/integration/orchestrators/test_agent_manager.py

Flow:

Request
↓
AgentManager
↓
AgentRegistry
↓
Agent

Purpose:

Ensure AgentManager correctly delegates requests.

Scenarios:

✓ Registered agent

✓ Agent not found

✓ Duplicate registration

✓ Multiple agents registered

Reason:

A bug here would prevent all agents from working.

---

## tests/integration/testcase/test_testcase_flow.py

Flow:

GenerateTestCasesRequest
↓
AgentManager
↓
TestCaseAgent
↓
FakeProvider
↓
TestCaseGenerationResponse

Purpose:

Verify the entire Test Case generation flow.

Scenarios:

✓ Generate login test cases

✓ Parse provider responses

✓ Produce expected response schema

Reason:

This test gives confidence that the whole feature works end-to-end without requiring an actual LLM server.

---

# Fixtures

Location:

```text
tests/fixtures/
```

Purpose:

Store reusable payloads and responses.

Examples:

```text
requests/login.json
requests/order.json
responses/login_testcases.json
llm/valid_response.json
```

Benefits:

* Avoid hardcoded data in tests.
* Easier maintenance.
* Easier creation of new scenarios.

---

# Fake Objects

## FakeProvider

Purpose:

Simulate an LLM provider.

Benefits:

* No network calls.
* Deterministic tests.
* Fast execution.

---

## FakeTestCaseAgent

Purpose:

Simulate agent behavior during orchestration tests.

Benefits:

* Tests AgentManager independently.
* Avoids coupling with TestCaseAgent implementation.

---

# Running Tests

Run all tests:

```bash
python -m pytest
```

Verbose output:

```bash
python -m pytest -v
```

Run a specific file:

```bash
python -m pytest tests/unit/agents/testcase/test_testcase_agent.py
```

---

# Code Coverage

Terminal report:

```bash
python -m pytest --cov=app --cov-report=term-missing
```

HTML report:

```bash
python -m pytest --cov=app --cov-report=html
start htmlcov/index.html
```

Coverage report explains:

* Total executable lines.
* Untested lines.
* Coverage percentage.
* Exact missing lines.

---

# Coverage Targets

| Module          | Target |
| --------------- | ------ |
| Request Tools   | 100%   |
| Agent Manager   | 100%   |
| Providers       | 100%   |
| TestCase Agent  | ≥ 90%  |
| Overall Project | ≥ 85%  |

---

# Adding New Features

Whenever a new agent is introduced:

Example:

```text
agents/
├── testcase/
├── workflow/
└── assistant/
```

Create:

```text
tests/unit/agents/workflow/
tests/integration/workflow/

tests/unit/agents/assistant/
tests/integration/assistant/
```

Every feature should include:

1. Unit tests
2. Integration tests
3. Fixtures
4. Fake providers if external dependencies exist

No feature should be merged without automated tests.
