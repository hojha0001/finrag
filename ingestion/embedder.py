import chromadb
from langchain_ollama import OllamaEmbeddings
import os, hashlib, uuid

_client     = chromadb.PersistentClient(path=os.getenv("CHROMA_PERSIST_DIR", "./chroma_db"))
_collection = _client.get_or_create_collection("finrag_docs")
_embedder   = OllamaEmbeddings(
    model=os.getenv("EMBEDDING_MODEL", "all-minilm"),
    base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
)

def embed_and_store(chunks: list[dict]) -> None:
    texts     = [c["content"] for c in chunks]
    metadatas = [c["metadata"] for c in chunks]

    # Fix: unique ID = hash of (source + page + content) to avoid duplicates
    ids = [
        hashlib.md5(
            f"{c['metadata'].get('source','')}-{c['metadata'].get('page','')}-{c['content']}".encode()
        ).hexdigest() + "-" + str(i)
        for i, c in enumerate(chunks)
    ]

    embeddings = _embedder.embed_documents(texts)
    _collection.upsert(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
    )