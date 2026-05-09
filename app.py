import streamlit as st
import uuid
from dotenv import load_dotenv
load_dotenv()

from ingestion.loader import ingest_documents
from agent.chain import FinRAGChain

st.set_page_config(
    page_title="FinRAG — Financial Intelligence Assistant",
    page_icon="💼",
    layout="wide",
)

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chain" not in st.session_state:
    st.session_state.chain = FinRAGChain()
if "ingested" not in st.session_state:
    st.session_state.ingested = False

chain = st.session_state.chain

with st.sidebar:
    st.title("💼 FinRAG")
    st.caption("100% Local · Powered by Ollama + gemma4:4b")
    st.divider()
    st.subheader("📄 Upload Filings")
    uploaded = st.file_uploader("Upload SEC filings (PDF/TXT)", type=["pdf","txt"], accept_multiple_files=True)
    if uploaded and st.button("Ingest Documents", type="primary"):
        with st.spinner("Parsing and indexing..."):
            count = ingest_documents(uploaded)
            st.session_state.ingested = True
            st.success(f"✅ {len(uploaded)} file(s) → {count} chunks indexed")
    st.divider()
    st.subheader("💡 Sample Questions")
    samples = [
        "What were Apple's main risk factors?",
        "How did revenue grow year over year?",
        "What is the capital allocation strategy?",
        "Summarize the business overview section.",
    ]
    for q in samples:
        if st.button(q, use_container_width=True):
            st.session_state.pending_query = q
    st.divider()
    if st.button("🗑 Clear conversation"):
        st.session_state.messages = []
        st.session_state.session_id = str(uuid.uuid4())
        st.rerun()

st.title("💼 FinRAG — Financial Intelligence Assistant")
st.caption("Ask questions about SEC filings · 100% local · No API key needed")

if not st.session_state.ingested:
    st.info("👈 Upload SEC filings (PDF) in the sidebar to get started.")

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg.get("citations"):
            with st.expander("📌 Sources", expanded=False):
                for c in msg["citations"]:
                    st.markdown(f"**[{c['index']}]** `{c['source']}` — Page {c['page']}")

query = st.session_state.pop("pending_query", None) or st.chat_input("Ask about any filing...")

if query:
    st.session_state.messages.append({"role":"user","content":query})
    with st.chat_message("user"):
        st.markdown(query)
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""
        citations = []
        for chunk in chain.invoke(query, session_id=st.session_state.session_id):
            if isinstance(chunk, dict) and "__citations__" in chunk:
                citations = chunk["__citations__"]
            else:
                full_response += chunk
                placeholder.markdown(full_response + "▌")
        placeholder.markdown(full_response)
        if citations:
            with st.expander("📌 Sources", expanded=True):
                for c in citations:
                    st.markdown(f"**[{c['index']}]** `{c['source']}` — Page {c['page']}")
    st.session_state.messages.append({"role":"assistant","content":full_response,"citations":citations})
