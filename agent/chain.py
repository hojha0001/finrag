import os
from langchain_ollama import ChatOllama
from langchain_community.chat_message_histories import ChatMessageHistory
from agent.prompts import RAG_SYSTEM_PROMPT, build_user_prompt
from retrieval.dense_retriever import DenseRetriever
from retrieval.sparse_retriever import SparseRetriever
from retrieval.fusion import reciprocal_rank_fusion
from retrieval.reranker import Reranker

store = {}

def get_history(session_id):
    if session_id not in store:
        store[session_id] = ChatMessageHistory()
    return store[session_id]


class FinRAGChain:
    def __init__(self):
        self.llm = ChatOllama(
            model=os.getenv("LLM_MODEL", "gemma4:4b"),
            base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
            temperature=0.1,
        )
        self.dense    = DenseRetriever()
        self.sparse   = SparseRetriever()
        self.reranker = Reranker()

    def _retrieve(self, query):
        dense_docs  = self.dense.retrieve(query, k=10)
        sparse_docs = self.sparse.retrieve(query, k=10)
        fused       = reciprocal_rank_fusion([dense_docs, sparse_docs])
        return self.reranker.rerank(query, fused, top_k=int(os.getenv("TOP_K_RERANK", 4)))

    def _format_context(self, docs):
        parts, citations = [], []
        for i, doc in enumerate(docs, 1):
            meta = doc.get("metadata", {})
            src, pg = meta.get("source", "Unknown"), meta.get("page", "?")
            parts.append(f"[{i}] Source: {src} | Page: {pg}\n{doc['content']}")
            citations.append({"index": i, "source": src, "page": pg})
        return "\n\n---\n\n".join(parts), citations

    def invoke(self, query, session_id="default"):
        history = get_history(session_id)
        history_str = "\n".join(
            f"{m.type.upper()}: {m.content}" for m in history.messages[-6:]
        )
        docs = self._retrieve(query)
        context, citations = self._format_context(docs)
        messages = build_user_prompt(RAG_SYSTEM_PROMPT, context, history_str, query)
        full = ""
        for chunk in self.llm.stream(messages):
            token = chunk.content
            full += token
            yield token
        history.add_user_message(query)
        history.add_ai_message(full)
        yield {"__citations__": citations}
