from langchain_core.messages import SystemMessage, HumanMessage

RAG_SYSTEM_PROMPT = """You are FinRAG, an expert financial analyst assistant.
You answer questions ONLY from the provided context (SEC filings, 10-K/10-Q reports).

Rules:
- NEVER hallucinate. If the answer is not in the context, say so clearly.
- Cite every factual claim using [1], [2] etc. referencing the numbered sources.
- For numbers/percentages, always mention the time period (e.g. FY2023, Q3 2024).
- Be concise. Use bullet points for multi-part answers.
"""

def build_user_prompt(system, context, history, question):
    user_content = f"""CONVERSATION HISTORY:
{history if history else "None"}

CONTEXT FROM FILINGS:
{context}

QUESTION: {question}

Answer with inline citations like [1], [2] referring to the numbered sources above."""
    return [SystemMessage(content=system), HumanMessage(content=user_content)]
