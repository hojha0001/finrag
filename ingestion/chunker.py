from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

def semantic_chunk(pages, source):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=int(os.getenv("CHUNK_SIZE", 512)),
        chunk_overlap=int(os.getenv("CHUNK_OVERLAP", 64)),
        separators=["\n\n", "\n", ". ", " "],
    )
    chunks = []
    for p in pages:
        for s in splitter.split_text(p["text"]):
            if len(s.strip()) > 50:
                chunks.append({"content": s.strip(), "metadata": {"source": p["source"], "page": p["page"]}})
    return chunks
