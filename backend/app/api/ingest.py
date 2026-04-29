import shutil
import uuid
from pathlib import Path
from typing import Any

from fastapi import APIRouter, File, Form, HTTPException, UploadFile

from backend.app.core.config import settings
from backend.app.core.dependencies import get_index
from backend.app.schemas.ingest import IngestResult
from backend.app.services.arxiv_service import download_pdf, fetch_arxiv_papers
from backend.app.services.pdf_parser_service import extract_pdf_contents

router = APIRouter()


def _section_docs(
    *,
    file_id: str,
    title: str,
    source: str,
    sections: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    docs: list[dict[str, Any]] = []
    for local_idx, section in enumerate(sections):
        docs.append(
            {
                "id": f"{file_id}-{local_idx}",
                "title": title,
                "heading": section.get("heading", "body"),
                "content": section.get("content", ""),
                "source": source,
                "page": section.get("page"),
                "content_type": "text",
            }
        )
    return docs


@router.post("/arxiv", response_model=list[IngestResult])
def ingest_arxiv(query: str = Form(...), max_results: int = Form(3)) -> list[dict[str, Any]]:
    if max_results < 1 or max_results > 20:
        raise HTTPException(status_code=400, detail="max_results must be between 1 and 20.")

    papers = fetch_arxiv_papers(query=query, max_results=max_results)
    results: list[dict[str, Any]] = []
    docs: list[dict[str, Any]] = []

    for paper in papers:
        pdf_url = paper.get("pdf_url")
        if not pdf_url:
            continue

        file_id = str(uuid.uuid4())
        local_path = settings.raw_pdf_dir / f"{file_id}.pdf"
        download_pdf(pdf_url, local_path)
        metadata = extract_pdf_contents(local_path, image_output_dir=settings.extracted_image_dir)

        docs.extend(
            _section_docs(
                file_id=file_id,
                title=paper.get("title", "Untitled"),
                source=pdf_url,
                sections=metadata.get("sections", []),
            )
        )
        results.append(
            {
                "source": pdf_url,
                "title": paper.get("title", "Untitled"),
                "summary": paper.get("summary", ""),
                "sections": metadata.get("sections", []),
            }
        )

    if docs:
        get_index().add_documents(docs)

    return results


@router.post("/upload", response_model=IngestResult)
def ingest_upload(pdf: UploadFile = File(...)) -> dict[str, Any]:
    if not pdf.filename or not pdf.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF uploads are supported.")

    file_id = str(uuid.uuid4())
    safe_filename = Path(pdf.filename).name
    local_path = settings.raw_pdf_dir / f"{file_id}.pdf"

    with local_path.open("wb") as f:
        shutil.copyfileobj(pdf.file, f)

    metadata = extract_pdf_contents(local_path, image_output_dir=settings.extracted_image_dir)
    sections = metadata.get("sections", [])

    docs = _section_docs(
        file_id=file_id,
        title=safe_filename,
        source=safe_filename,
        sections=sections,
    )
    if docs:
        get_index().add_documents(docs)

    summary = sections[0].get("content", "")[:320] if sections else ""
    return {
        "source": safe_filename,
        "title": safe_filename,
        "summary": summary,
        "sections": sections,
    }
