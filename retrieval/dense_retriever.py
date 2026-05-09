import chromadb
from langchain_ollama import OllamaEmbeddings
import os

class DenseRetriever:
    def __init__(self):
        client   = chromadb.PersistentClient(path=os.getenv("CHROMA_PERSIST_DIR", "./chroma_db"))
        self.col = client.get_or_create_collection("finrag_docs")
        self.emb = OllamaEmbeddings(
            model=os.getenv("EMBEDDING_MODEL", "all-minilm"),
            base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        )

    def retrieve(self, query, k=10):
        q_emb   = self.emb.embed_query(query)
        results = self.col.query(query_embeddings=[q_emb], n_results=k)
        if not results["documents"][0]:
            return []
        return [
            {"content": doc, "metadata": meta}
            for doc, meta in zip(results["documents"][0], results["metadatas"][0])
        ]
