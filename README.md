# Courier Agents

Courier Agents is a FastAPI service for AI-assisted Courier capabilities. The
current implemented agent generates API request test cases. The architecture is
prepared for workflow and assistant agents plus multiple LLM providers.

## Current Status

- Implemented: Test Case Generator
- Planned: Workflow Generator
- Planned: Assistant Agent
- Provider implemented: Ollama
- Provider abstractions present: OpenAI, Gemini, Claude

## Architecture

```txt
courier-agents/
|-- app/
|   |-- agents/
|   |   |-- testcase/
|   |   |-- workflow/
|   |   `-- assistant/
|   |-- api/
|   |-- config/
|   |-- orchestrators/
|   |-- providers/
|   |   |-- ollama/
|   |   |-- openai/
|   |   |-- gemini/
|   |   `-- claude/
|   |-- schemas/
|   |   |-- dto/
|   |   |-- requests/
|   |   |-- responses/
|   |   `-- enums/
|   |-- shared/
|   `-- tools/
|-- prompts/
|-- tests/
|-- main.py
`-- README.md
```

Dependency direction:

```txt
API -> Orchestrators -> Agents -> Providers -> Tools
```

The active request path is:

```txt
app/api/testcase_routes.py
  -> app/orchestrators/agent_manager.py
  -> app/agents/registry.py
  -> app/agents/testcase/generator.py
  -> app/providers/factory.py
  -> app/providers/ollama/client.py
  -> app/tools/request/body.py
```

## API

```http
GET  /api/v1/testcases/greeting
POST /api/v1/testcases/generate
```

Example request:

```json
{
  "request": {
    "name": "Login",
    "method": "POST",
    "uri": "/login",
    "raw_body": "{\"email\":\"user@example.com\",\"password\":\"secret\"}"
  },
  "prompt": "Generate positive, negative, and edge test cases."
}
```

## Configuration

Copy `.env.example` to `.env` and adjust values.

```env
APP_NAME="Courier Agents"
APP_ENV="development"
APP_PORT=8081
APP_VERSION="1.0.0"
LOG_LEVEL="INFO"

DEFAULT_PROVIDER="ollama"
DEFAULT_MODEL="gemma4:31b-cloud"

OLLAMA_URL="http://localhost:11434"
OLLAMA_MODEL="gemma4:31b-cloud"

OPENAI_API_KEY=""
OPENAI_MODEL=""

GEMINI_API_KEY=""
GEMINI_MODEL=""

CLAUDE_API_KEY=""
CLAUDE_MODEL=""
```

## Run

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8081
```

## Test

```bash
python -m unittest discover -s tests
```

## Extension Points

- Add new agents by implementing `BaseAgent` and registering them in
  `app/agents/registry.py`.
- Add new providers by implementing `BaseLLMProvider` and wiring them in
  `app/providers/factory.py`.
- Add tools through `ToolRegistry` and keep concrete tool logic under
  `app/tools/`.
- Keep API schemas under `app/schemas/requests` and
  `app/schemas/responses`; keep shared transport DTOs under
  `app/schemas/dto`.
