import chromadb
from rank_bm25 import BM25Okapi
import os

class SparseRetriever:
    def __init__(self):
        client   = chromadb.PersistentClient(path=os.getenv("CHROMA_PERSIST_DIR", "./chroma_db"))
        self.col = client.get_or_create_collection("finrag_docs")

    def retrieve(self, query, k=10):
        all_docs = self.col.get()
        if not all_docs["documents"]:
            return []
        corpus = [d.split() for d in all_docs["documents"]]
        bm25   = BM25Okapi(corpus)
        scores = bm25.get_scores(query.split())
        top_i  = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
        return [
            {"content": all_docs["documents"][i], "metadata": all_docs["metadatas"][i]}
            for i in top_i
        ]
