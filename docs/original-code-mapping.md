# Original Code Mapping

Your original single-file `app.py` was split into:

- `backend/app/main.py`
- `backend/app/api/health.py`
- `backend/app/api/ingest.py`
- `backend/app/api/search.py`
- `backend/app/api/chat.py`

Your original `vector_store.py` was split into:

- `backend/app/services/embedding_service.py`
- `backend/app/services/reranker_service.py`
- `backend/app/services/llm_service.py`
- `backend/app/stores/hybrid_index.py`

Your original `pipelines.py` logic was split into:

- `backend/app/services/arxiv_service.py`
- `backend/app/services/pdf_parser_service.py`
- `backend/app/services/chunking_service.py`
