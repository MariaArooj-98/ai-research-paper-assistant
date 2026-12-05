# Proposed architecture

Open-access PDFs → page-aware extraction → embedding index → retriever → citation-backed answer → Streamlit

## Implemented boundary

A page-aware text chunker that validates its parameters and preserves page and character offsets.

The starter accepts extracted page text. PDF ingestion, embeddings, the LLM, and hallucination evaluation are roadmap items.
