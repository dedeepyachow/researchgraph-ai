# Architecture

## Current version

```text
FastAPI
  ├── /ingest/arxiv
  ├── /ingest/upload
  ├── /search
  └── /query

Ingestion
  ├── arXiv fetch
  ├── PDF download/upload
  ├── text extraction
  ├── table extraction
  ├── image extraction
  ├── equation detection
  └── OCR fallback

Retrieval
  ├── SentenceTransformer embeddings
  ├── BM25 keyword search
  ├── hybrid score
  └── cross-encoder reranking

Generation
  ├── mock LLM for dev/test
  └── llama-cpp local LLM for real generation
```

## Why this structure is professional

The repository separates API routes, schemas, services, stores, config, tests, and documentation. This makes the code easier to maintain, test, and upgrade.

## Upgrade roadmap

1. Add persistent SQL metadata store
2. Add Qdrant/FAISS/Chroma vector persistence
3. Add table-to-markdown indexing
4. Add figure caption extraction
5. Add source citations in answers
6. Add research graph extraction
7. Add literature review agent
8. Add React frontend
9. Add GitHub Actions CI
