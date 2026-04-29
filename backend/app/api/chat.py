from fastapi import APIRouter, HTTPException

from backend.app.core.config import settings
from backend.app.core.dependencies import get_index, get_llm, get_reranker
from backend.app.core.exceptions import LocalLLMNotConfiguredError
from backend.app.schemas.chat import ChatRequest, QueryResponse

router = APIRouter()


def _answer_question(question: str) -> dict:
    candidates = get_index().search(question, top_k=settings.retrieval_top_k)
    reranked = get_reranker().rerank(question, candidates, top_k=settings.rerank_top_k)

    if not reranked:
        raise HTTPException(status_code=404, detail="No indexed documents available.")

    prompt_sections = "\n\n".join(
        [f"[{item.get('heading', 'body')}] {item.get('content', '')}" for item in reranked]
    )
    prompt = (
        "You are a research copilot. Answer concisely using only the information provided. "
        "If the answer is not in the context, say that the indexed papers do not contain enough evidence.\n\n"
        f"Query: {question}\n\nContext:\n{prompt_sections}\n\nAnswer:"
    )

    try:
        answer = get_llm().generate(prompt)
    except LocalLLMNotConfiguredError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    return {"query": question, "answer": answer, "context": reranked}


@router.get("/query", response_model=QueryResponse)
def query(q: str) -> dict:
    return _answer_question(q)


@router.post("/chat", response_model=QueryResponse)
def chat(request: ChatRequest) -> dict:
    return _answer_question(request.question)
