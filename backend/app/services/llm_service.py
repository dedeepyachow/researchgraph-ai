from backend.app.core.exceptions import LocalLLMNotConfiguredError

try:
    from llama_cpp import Llama
except ImportError:  # pragma: no cover - optional dependency
    Llama = None


class LocalLLM:
    def __init__(self, provider: str = "mock", model_path: str | None = None):
        self.provider = provider
        self.model_path = model_path
        self.client = None

        if self.provider == "local":
            if not self.model_path:
                raise LocalLLMNotConfiguredError(
                    "Local LLM not configured. Set LLM_MODEL_PATH or use LLM_PROVIDER=mock."
                )
            if Llama is None:
                raise LocalLLMNotConfiguredError(
                    "llama-cpp-python is not installed. Run: pip install -r requirements-llm.txt"
                )
            self.client = Llama(model_path=self.model_path)

    def generate(self, prompt: str, max_tokens: int = 512) -> str:
        if self.provider == "mock":
            return (
                "Mock answer: the retrieval and reranking pipeline is working. "
                "Switch LLM_PROVIDER=local and set LLM_MODEL_PATH to generate real local LLM answers."
            )

        if self.client:
            response = self.client.create_completion(
                prompt=prompt,
                max_tokens=max_tokens,
                temperature=0.2,
            )
            return response["choices"][0]["text"].strip()

        raise LocalLLMNotConfiguredError(
            "Local LLM not configured. Set LLM_MODEL_PATH or use LLM_PROVIDER=mock."
        )
