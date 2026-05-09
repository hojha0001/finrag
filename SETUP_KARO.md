# FinRAG — Setup Guide (Ollama / 100% Local)

## Step 1 — Ollama models install karo
```bash
ollama pull gemma4:4b
ollama pull all-minilm
```

## Step 2 — Python environment banao
```bash
cd finrag
python -m venv .venv

# Windows:
.venv\Scripts\activate

# Mac/Linux:
source .venv/bin/activate

pip install -r requirements.txt
```

## Step 3 — SEC filings download karo
```bash
python download_filings.py
```

## Step 4 — App chalao
```bash
streamlit run app.py
```
Browser mein `http://localhost:8501` open hoga.
Sidebar mein `data/sample/` ke files upload karo aur questions poochho!

## Step 5 — GitHub pe push karo
```bash
git init
git add .
git commit -m "feat: FinRAG — local RAG on SEC filings using Ollama"
git branch -M main
git remote add origin https://github.com/hojha0001/finrag.git
git push -u origin main
```
