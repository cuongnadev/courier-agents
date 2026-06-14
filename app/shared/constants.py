APP_NAME = "Courier Agents"
APP_DESCRIPTION = "API for generating AI-assisted Courier artifacts."
APP_VERSION = "1.0.0"
APP_ENV = "development"
APP_PORT = 8081

API_V1_PREFIX = "/api/v1"
TESTCASE_API_PREFIX = f"{API_V1_PREFIX}/testcases"

DEFAULT_PROVIDER = "ollama"
DEFAULT_LLM_MODEL = "gemma4:31b-cloud"
DEFAULT_OLLAMA_URL = "http://localhost:11434"
DEFAULT_LOG_LEVEL = "INFO"

ENV_FILE_NAME = ".env"

JSON_RESPONSE_FORMAT = "json"
TEST_CASE_JSON_EXAMPLE = (
    '{"generatedTestCases":[{"name":"string","expectedStatus":200,'
    '"body":{},"isPositiveCase":true}]}'
)

MIN_HTTP_STATUS_CODE = 100
MAX_HTTP_STATUS_CODE = 599
BAD_GATEWAY_STATUS_CODE = 502

TEST_CASE_NAME_PREFIX_PATTERN = r"^\s*(positive|negative)\s+case\s*[-:]\s*"
JSON_OBJECT_OR_ARRAY_PATTERN = r"(\{.*\}|\[.*\])"
