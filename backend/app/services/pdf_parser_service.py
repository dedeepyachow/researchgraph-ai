import re
from pathlib import Path
from typing import Any

import fitz
import pdfplumber
from PIL import Image
import pytesseract

from backend.app.services.chunking_service import section_chunker


def extract_pdf_contents(pdf_path: str | Path, image_output_dir: str | Path | None = None) -> dict[str, Any]:
    pdf_path = Path(pdf_path)
    image_dir = Path(image_output_dir) if image_output_dir else pdf_path.parent / "extracted_images"
    image_dir.mkdir(parents=True, exist_ok=True)

    text_blocks: list[dict[str, Any]] = []
    images: list[dict[str, Any]] = []
    tables: list[dict[str, Any]] = []

    with fitz.open(pdf_path) as doc:
        for page_num, page in enumerate(doc, start=1):
            page_text = page.get_text("text")
            equations = find_equations(page_text)
            text_blocks.append(
                {
                    "page": page_num,
                    "text": page_text,
                    "equations": equations,
                }
            )

            for img_index, img in enumerate(page.get_images(full=True), start=1):
                xref = img[0]
                base_image = doc.extract_image(xref)
                image_bytes = base_image["image"]
                img_ext = base_image.get("ext", "png")
                image_path = image_dir / f"{pdf_path.stem}_page_{page_num}_img_{img_index}.{img_ext}"
                with image_path.open("wb") as img_file:
                    img_file.write(image_bytes)
                images.append({"page": page_num, "path": str(image_path)})

    with pdfplumber.open(pdf_path) as pdf:
        for page_num, page in enumerate(pdf.pages, start=1):
            try:
                page_tables = page.extract_tables()
                for table in page_tables:
                    if table:
                        tables.append({"page": page_num, "table": table})
            except Exception:
                continue

    if not any(block["text"].strip() for block in text_blocks):
        text_blocks = ocr_pdf(pdf_path)

    raw_text = "\n\n".join(block["text"] for block in text_blocks)
    sections = section_chunker(raw_text)

    return {
        "text_blocks": text_blocks,
        "sections": sections,
        "images": images,
        "tables": tables,
    }


def find_equations(text: str) -> list[str]:
    patterns = [r"\\\((.*?)\\\)", r"\\\[(.*?)\\\]", r"\$\$(.*?)\$\$", r"\$(.*?)\$"]
    matches: list[str] = []
    for pattern in patterns:
        matches.extend(re.findall(pattern, text, re.S))
    return [m.strip() for m in matches if m.strip()][:10]


def ocr_pdf(pdf_path: str | Path) -> list[dict[str, Any]]:
    blocks: list[dict[str, Any]] = []
    with fitz.open(pdf_path) as doc:
        for page_num, page in enumerate(doc, start=1):
            pix = page.get_pixmap(dpi=200)
            mode = "RGBA" if pix.alpha else "RGB"
            image = Image.frombytes(mode, [pix.width, pix.height], pix.samples)
            if mode == "RGBA":
                image = image.convert("RGB")
            text = pytesseract.image_to_string(image)
            blocks.append({"page": page_num, "text": text, "equations": find_equations(text)})
    return blocks
