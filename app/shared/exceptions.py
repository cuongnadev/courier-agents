class CourierAgentsError(Exception):
    """Base exception for application-level errors."""


class ConfigurationError(CourierAgentsError):
    """Raised when runtime configuration is invalid."""


class ProviderError(CourierAgentsError):
    """Raised when an LLM provider fails or returns unsupported output."""


class ProviderFeatureNotSupported(ProviderError):
    """Raised when a provider does not implement a requested capability."""


class AgentNotFoundError(CourierAgentsError):
    """Raised when an agent is not registered."""


class ToolNotFoundError(CourierAgentsError):
    """Raised when a requested tool does not exist in a registry."""


class ModelOutputError(CourierAgentsError):
    """Raised when a model response cannot be parsed or validated."""
