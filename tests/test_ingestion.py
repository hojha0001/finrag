import pytest

def test_chunker_basic():
    from ingestion.chunker import semantic_chunk
    pages = [{"text": "Apple reported revenue of $383 billion in FY2023. " * 20, "page": 1, "source": "test.pdf"}]
    chunks = semantic_chunk(pages, source="test.pdf")
    assert len(chunks) > 0
    assert all("content" in c for c in chunks)
    assert all("metadata" in c for c in chunks)
