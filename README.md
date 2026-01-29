# Ask Supply Chain Intelligence Chatbot (Sandbox) — Starter Repository

A beginner-friendly Python project that demonstrates **LLM + RAG + MCP-style tools + Agentic RAG** with a simple UI.This sandbox uses local stubs so you can run and see an end-to-end flow without real cloud connections. Later, you can swap the stubs for **Azure Cosmos DB (vector index)** and **Databricks SQL** tools.

## Quickstart (local demo)
```bash
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
streamlit run ui/streamlit_app.py
```
