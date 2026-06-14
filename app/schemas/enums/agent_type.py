from enum import Enum


class AgentType(str, Enum):
    TESTCASE = "testcase"
    WORKFLOW = "workflow"
    ASSISTANT = "assistant"
