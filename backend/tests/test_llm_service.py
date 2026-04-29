from backend.app.services.llm_service import LocalLLM


def test_mock_llm_generates_response():
    llm = LocalLLM(provider="mock")
    answer = llm.generate("Hello")
    assert "Mock answer" in answer
