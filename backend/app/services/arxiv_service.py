import re
from pathlib import Path
from typing import Any

import requests

from backend.app.core.config import settings


def fetch_arxiv_papers(query: str, max_results: int = 3) -> list[dict[str, Any]]:
    params = {
        "search_query": query,
        "start": 0,
        "max_results": max_results,
    }
    response = requests.get(settings.arxiv_api_url, params=params, timeout=20)
    if response.status_code != 200:
        raise RuntimeError(f"arXiv API error: {response.status_code}")

    entries: list[dict[str, Any]] = []
    raw = response.text
    items = raw.split("<entry>")[1:]
    for item in items:
        title = _extract_xml(item, "title").replace("\n", " ").strip()
        summary = _extract_xml(item, "summary").replace("\n", " ").strip()
        pdf_url = _extract_pdf_url(item)
        authors = [a for a in re.findall(r"<name>(.*?)</name>", item)]
        entries.append(
            {
                "title": title,
                "summary": summary,
                "pdf_url": pdf_url,
                "authors": authors,
            }
        )
    return entries


def _extract_xml(raw: str, tag: str) -> str:
    match = re.search(fr"<{tag}[^>]*>(.*?)</{tag}>", raw, re.S)
    return match.group(1).strip() if match else ""


def _extract_pdf_url(raw: str) -> str:
    match = re.search(r'<link title="pdf" href="(.*?)"', raw)
    return match.group(1) if match else ""


def download_pdf(url: str, path: str | Path) -> Path:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)

    response = requests.get(url, stream=True, timeout=30)
    response.raise_for_status()
    with destination.open("wb") as f:
        for chunk in response.iter_content(1024 * 16):
            if chunk:
                f.write(chunk)
    return destination
