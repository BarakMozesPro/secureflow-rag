# SecureFlow RAG — Security Knowledge Base with Retrieval-Augmented Generation

![Python](https://img.shields.io/badge/python-3.11-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
![Build](https://img.shields.io/badge/build-passing-brightgreen)

A privacy-first, local-first RAG (Retrieval-Augmented Generation) knowledge base for security workflows. Ingest security documents, query them with natural language, and get context-augmented responses from your choice of LLM — all without sending data to the cloud.

---

## Architecture

```mermaid
flowchart TD
    subgraph Ingestion
        A[Security Documents] --> B[Ingestion Pipeline]
        B --> C[Embedding Model]
        C --> D[(Vector Store)]
    end

    subgraph Query
        E[Security Query] --> F[RAG Engine]
        F --> D
        D --> G[Retrieved Context]
        G --> H[LLM]
        H --> I[Augmented Response]
    end

    subgraph Interface
        F --> J[FastAPI Server]
        J --> K[Web UI / API Clients]
    end
```

---

## Features

- **RAG pipeline** — document chunking, vector similarity search, and context-augmented LLM responses
- **8 LLM backend providers** — OpenAI, Azure OpenAI, Ollama, llama-cpp, Gemini, SageMaker, vLLM, OpenAI-compatible
- **5+ vector store adapters** — Chroma, Qdrant, Postgres (pgvector), Milvus, ClickHouse, SimpleVectorStore
- **FastAPI server** with OpenAI-compatible API (`/v1/chat/completions`, `/v1/ingest`, `/v1/chunks`)
- **Dependency injection** with [Injector](https://injector.readthedocs.io/) for clean, testable architecture
- **Gradio web UI** with RAG, search, and summarize modes
- **File watcher** — auto-ingest documents dropped into a watch folder
- **Multi-format ingestion** — PDF, DOCX, TXT, CSV, HTML, Markdown, and more

---

## Quick Start

```bash
# Install dependencies
poetry install

# Start with default (mock) settings
python -m secureflow_rag

# Start with OpenAI backend
PGPT_PROFILES=openai python -m secureflow_rag

# Start with local Ollama backend
PGPT_PROFILES=ollama python -m secureflow_rag
```

The server starts at `http://localhost:8001`. The Gradio UI is available at `http://localhost:8001`.

---

## Usage Example

```python
import requests

# Ingest a security document
with open("cve-report.pdf", "rb") as f:
    requests.post("http://localhost:8001/v1/ingest/file", files={"file": f})

# Query the knowledge base with RAG
response = requests.post(
    "http://localhost:8001/v1/chat/completions",
    json={
        "messages": [{"role": "user", "content": "What are the critical CVEs from Q1 2024?"}],
        "use_context": True,
        "stream": False,
    }
)
print(response.json()["choices"][0]["message"]["content"])
```

---

## Project Structure

```
secureflow_rag/
├── settings/          # Pydantic settings classes per component
├── components/
│   ├── ingest/        # Document ingestion pipeline
│   ├── llm/           # LLM backend factories (8 providers)
│   ├── embedding/     # Embedding model backends
│   ├── vector_store/  # Vector store adapters
│   └── node_store/    # Document node persistence
├── server/
│   ├── chat/          # RAG chat endpoint
│   ├── ingest/        # Ingest & file-watcher endpoints
│   ├── chunks/        # Chunk retrieval endpoint
│   ├── embeddings/    # Embedding endpoint
│   ├── recipes/       # Summarization recipe
│   └── health/        # Health check endpoint
├── open_ai/           # OpenAI-compatible API layer
├── ui/                # Gradio web interface
├── di.py              # Dependency injection wiring
└── main.py            # FastAPI app factory
settings*.yaml         # Profile configs (openai, ollama, local, etc.)
```

---

## Configuration

Settings are managed via YAML profiles and Pydantic models. Select a profile with `PGPT_PROFILES`:

| Profile | Backend |
|---------|---------|
| `settings.yaml` | Mock (default) |
| `settings-openai.yaml` | OpenAI GPT-4 |
| `settings-ollama.yaml` | Local Ollama |
| `settings-local.yaml` | llama-cpp (CPU) |
| `settings-gemini.yaml` | Google Gemini |
| `settings-azopenai.yaml` | Azure OpenAI |

---

## What I Learned

Building SecureFlow RAG deepened my understanding of the **RAG architecture**:

- **Document chunking strategy** matters enormously — chunk size and overlap directly affect retrieval quality
- **Vector similarity search** using cosine similarity on dense embeddings enables semantic (not just keyword) retrieval
- **Context-augmented generation** — injecting retrieved chunks into the LLM prompt as context dramatically improves answer accuracy
- **Backend abstraction** via factory pattern makes it easy to swap LLMs and vector stores without changing business logic
- **Dependency injection** (Injector) keeps components decoupled and testable at scale

---

## Credit

Built upon **[PrivateGPT](https://github.com/zylon-ai/private-gpt)** by [Zylon](https://zylon.ai) — licensed under the [Apache 2.0 License](LICENSE).

---

## License

[Apache 2.0](LICENSE) — see the LICENSE file for details.
