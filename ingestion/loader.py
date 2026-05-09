import pdfplumber, io
from ingestion.chunker import semantic_chunk
from ingestion.embedder import embed_and_store

def ingest_documents(uploaded_files):
    total = 0
    for f in uploaded_files:
        pages  = _extract_text(f)
        chunks = semantic_chunk(pages, source=f.name)
        embed_and_store(chunks)
        total += len(chunks)
    return total

def _extract_text(file):
    pages = []
    if file.name.endswith(".pdf"):
        with pdfplumber.open(io.BytesIO(file.read())) as pdf:
            for i, page in enumerate(pdf.pages, 1):
                text = page.extract_text() or ""
                if text.strip():
                    pages.append({"text": text, "page": i, "source": file.name})
    else:
        text = file.read().decode("utf-8", errors="ignore")
        pages.append({"text": text, "page": 1, "source": file.name})
    return pages
