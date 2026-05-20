# Autonomous Agent Driven QE Framework

Autonomous Agent Driven QE Framework is a Python-based project scaffold for building autonomous QE workflows with an AI-assisted backend, interactive frontend, orchestration layer, and retrieval-augmented generation.

## Stack

- FastAPI backend for APIs and service endpoints
- Streamlit frontend for interactive testing workflows
- LangGraph orchestration for agentic test execution flows
- LangChain and ChromaDB for RAG
- OpenAI for LLM calls and embeddings

## Project Structure

```text
Autonomous Agent Driven QE Framework/
├── backend/
│   ├── api/
│   ├── core/
│   ├── models/
│   ├── orchestration/
│   ├── rag/
│   └── services/
├── data/
│   └── chroma/
├── docs/
├── frontend/
│   └── pages/
├── tests/
├── .env
├── README.md
└── requirements.txt
```

## Getting Started

1. Create and activate a virtual environment with `python -m venv .venv` and `.venv\Scripts\Activate.ps1`.
2. Install dependencies with `python -m pip install -r requirements.txt`.
3. Add your OpenAI API key to `.env`.
4. Build the FastAPI, Streamlit, LangGraph, and RAG implementation in the placeholder modules.

## Run the UI

```powershell
.venv\Scripts\python -m streamlit run ui/app.py
```

## Verify the Build

```powershell
.venv\Scripts\python -m pip check
.venv\Scripts\python -m pytest
```
