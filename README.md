# 💼 FinRAG — Financial Intelligence Assistant

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=flat-square&logo=python)
![LangChain](https://img.shields.io/badge/LangChain-0.2+-green?style=flat-square)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-red?style=flat-square&logo=streamlit)
![Ollama](https://img.shields.io/badge/Ollama-Local-orange?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-lightgrey?style=flat-square)

> **Ask questions about SEC filings, 10-K/10-Q reports, and earnings call transcripts — in plain English. 100% local, no API key needed.**

## 🎬 Demo
![FinRAG Demo](assets/demo.gif)

## 🧠 Architecture
```
User Query → Streamlit UI → Query Rewriter
    → Dense Retriever (ChromaDB + all-minilm)
    → Sparse Retriever (BM25)
    → Reciprocal Rank Fusion
    → Cross-Encoder Reranker
    → LLM Generator (Ollama gemma4:4b)
    → Grounded Answer + Citations
```

## ✨ Features
| Feature | Details |
|---|---|
| 📄 Multi-doc ingestion | PDF, HTM, TXT SEC filings |
| 🔍 Hybrid retrieval | Dense + Sparse with RRF fusion |
| 🏆 Re-ranking | Cross-encoder for precision |
| 💬 Multi-turn chat | Conversation memory |
| 📌 Citations | Source + page number per answer |
| ⚡ Streaming | Token-by-token response |
| 🆓 100% Free | Runs fully on Ollama — no API key |

## 🚀 Quickstart
```bash
git clone https://github.com/hojha0001/finrag.git
cd finrag
python -m venv .venv && .venv\Scripts\activate  # Windows
pip install -r requirements.txt
ollama pull gemma4:4b && ollama pull all-minilm
python download_filings.py
streamlit run app.py
```

## 📄 License
MIT © [Himanshu S Ojha](https://github.com/hojha0001)
