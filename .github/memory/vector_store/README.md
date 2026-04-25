# Vector Store

Stores embeddings for semantic search over codebase artifacts,
documentation, and prior agent outputs.

## Purpose
- Enable agents to retrieve relevant prior context via semantic similarity
- Index: source files, docstrings, agent outputs, architecture decisions

## Integration
- Embedding model: `text-embedding-3-small` (OpenAI) or local equivalent
- Vector DB: Chroma (default) or pgvector (production)
- Index updated on each successful orchestration run

## Configuration
Set the following environment variables:
```
VECTOR_STORE_PROVIDER=chroma   # chroma | pgvector
VECTOR_STORE_PATH=.github/memory/vector_store/db
OPENAI_API_KEY=...             # for embedding generation
```

## Usage
```python
from memory.vector_store.client import VectorStoreClient

client = VectorStoreClient()
results = await client.search("JWT authentication", top_k=5)
```
