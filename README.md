# ResearchGraph AI: Multimodal Research Copilot

ResearchGraph AI is a FastAPI-based research copilot that ingests scientific papers from arXiv and uploaded PDFs, extracts paper content, builds a hybrid retrieval index, reranks evidence, and answers research questions using a local or mock LLM.

This repository is structured like a real engineering project, not a single-file prototype. It includes separated API routers, services, stores, schemas, configuration, tests, environment templates, Docker files, and Git workflow documentation.

## Current capabilities

- arXiv paper search and PDF download
- PDF upload endpoint
- PDF text extraction using PyMuPDF
- Table extraction using pdfplumber
- Image extraction from PDFs
- Equation-pattern detection
- OCR fallback for scanned PDFs using Tesseract
- Section/chunk generation
- Dense embeddings using SentenceTransformers
- BM25 keyword retrieval
- Hybrid retrieval
- Cross-encoder reranking
- Local LLM support through llama-cpp-python
- Mock LLM mode for development and testing
- FastAPI routes for health, ingestion, search, and query
- Pytest-based test setup
- Virtual environment friendly setup

## Repository structure

```text
researchgraph-ai/
├── backend/
│   ├── app/
│   │   ├── api/          # FastAPI routes
│   │   ├── core/         # config, logging, dependencies
│   │   ├── schemas/      # Pydantic models
│   │   ├── services/     # arXiv, PDF parsing, embeddings, LLM, reranking
│   │   ├── stores/       # hybrid retrieval index
│   │   ├── db/           # future database models/session
│   │   └── utils/        # file/text helpers
│   ├── data/             # local runtime data, ignored by Git
│   └── tests/            # unit/API tests
├── docs/                 # architecture and Git workflow notes
├── scripts/              # local helper scripts
├── notebooks/            # future experiments
├── requirements.txt
├── requirements-dev.txt
├── requirements-llm.txt
├── Dockerfile
├── docker-compose.yml
└── Makefile
```

## 1. Create and activate a virtual environment

Use a virtual environment so this project does not pollute your global Python setup.

```bash
cd researchgraph-ai
python3.11 -m venv .venv-dev
source .venv-dev/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

If your system does not have `python3.11`, use:

```bash
python3 -m venv .venv-dev
source .venv-dev/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

## 2. Create local environment files

```bash
cp .env.dev.example .env.dev
cp .env.test.example .env.test
```

The default development setup uses `LLM_PROVIDER=mock`, so you can test the full API without downloading a local GGUF model first.

## 3. Run the backend locally

```bash
ENV_FILE=.env.dev uvicorn backend.app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

Health check:

```bash
curl http://127.0.0.1:8000/health
```

## 4. Run tests

```bash
ENV_FILE=.env.test pytest backend/tests -v
```

Or use the Makefile:

```bash
make setup-dev
make run-dev
make test
```

## 5. Optional: install local LLM support

The core app works in mock mode. For real local LLM generation, install optional dependencies:

```bash
pip install -r requirements-llm.txt
```

Then update `.env.dev`:

```env
LLM_PROVIDER=local
LLM_MODEL_PATH=/absolute/path/to/your/model.gguf
```

## 6. Optional: install Tesseract for OCR

OCR fallback requires the Tesseract binary.

On macOS:

```bash
brew install tesseract
```

On Ubuntu/Debian:

```bash
sudo apt-get update
sudo apt-get install -y tesseract-ocr
```

## 7. API examples

### Ingest papers from arXiv

```bash
curl -X POST "http://127.0.0.1:8000/ingest/arxiv" \
  -F "query=cat:cs.CL retrieval augmented generation" \
  -F "max_results=2"
```

### Upload a PDF

```bash
curl -X POST "http://127.0.0.1:8000/ingest/upload" \
  -F "pdf=@/path/to/paper.pdf"
```

### Search indexed chunks

```bash
curl "http://127.0.0.1:8000/search?q=What%20retrieval%20method%20is%20used"
```

### Ask a research question

```bash
curl "http://127.0.0.1:8000/query?q=What%20is%20the%20main%20method%20used%20in%20these%20papers"
```

## 8. GitHub setup

Initialize Git:

```bash
git init
git branch -M main
git add .
git commit -m "chore: initialize researchgraph-ai repository"
```

Create a GitHub repository named `researchgraph-ai`, then connect it:

```bash
git remote add origin https://github.com/YOUR_USERNAME/researchgraph-ai.git
git push -u origin main
```

Create a development branch:

```bash
git checkout -b develop
git push -u origin develop
```

For new work:

```bash
git checkout develop
git checkout -b feature/pdf-parser-improvements
# make changes
pytest backend/tests -v
git add .
git commit -m "feat(parser): improve PDF parsing pipeline"
git push -u origin feature/pdf-parser-improvements
```

Then open a Pull Request from `feature/pdf-parser-improvements` into `develop`. When stable, merge `develop` into `main`.

## Resume positioning

You can describe this project as:

```text
Built ResearchGraph AI, a multimodal research copilot using FastAPI, arXiv ingestion, PDF parsing, OCR, table/image extraction, hybrid dense/BM25 retrieval, cross-encoder reranking, and local LLM generation with a production-style Git workflow.
```

You can describe your Git/GitHub workflow as:

```text
Maintained a production-style Git workflow with feature branches, develop/main separation, semantic commits, environment-specific configuration, release-ready documentation, and test execution before merges.
```

## Roadmap

- Persist metadata in PostgreSQL or SQLite
- Persist vectors in Qdrant, FAISS, or Chroma
- Add page-level citations
- Add figure-caption extraction
- Add table-to-markdown indexing
- Add paper comparison agent
- Add literature review generator
- Add research graph extraction
- Add frontend with React
- Add GitHub Actions CI
