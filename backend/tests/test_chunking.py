from backend.app.services.chunking_service import section_chunker


def test_section_chunker_detects_abstract_and_conclusion():
    text = "Abstract\nThis is a paper.\n\nIntroduction\nThis introduces the work.\n\nConclusion\nDone."
    chunks = section_chunker(text, chunk_size=20)
    headings = {chunk["heading"].lower() for chunk in chunks}
    assert any("abstract" in heading for heading in headings)
    assert any("conclusion" in heading for heading in headings)
