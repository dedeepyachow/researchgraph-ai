class ResearchGraphError(Exception):
    """Base project exception."""


class LocalLLMNotConfiguredError(ResearchGraphError):
    """Raised when the local LLM is requested but not configured."""
