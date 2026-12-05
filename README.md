# AI-Powered Research Paper Assistant

## Current status

**In Development (starter).** A page-aware text chunker that validates its parameters and preserves page and character offsets.

## Project overview

Explore academic papers through evidence-linked questions, summaries, and cross-paper comparisons.

## Problem statement

Readers need to trace synthesized claims back to the original papers and distinguish conflicting findings.

## Research objectives

Retrieve relevant passages, compare findings across studies, and test whether generated claims are supported by cited evidence.

## Proposed methodology

1. Extract page-labeled text from open-access PDFs and keep stable document identifiers.
2. Embed passages with a Hugging Face model and index them with FAISS.
3. Retrieve evidence for a question, then generate a citation-backed answer or abstain when evidence is insufficient.
4. Expose summaries and comparisons in Streamlit, then audit citations and unsupported claims.

## Technology stack

The current starter uses Python 3.10+ and the standard library. Proposed stack: Python, LangChain, FAISS, Hugging Face, Streamlit, LLMs.

## Dataset sources

Use OpenAlex to discover research metadata and fetch full text only from open-access sources with suitable reuse terms. Keep document and page provenance.

- [OpenAlex documentation](https://docs.openalex.org/)

## Installation and checks

With Python 3.10 or later, clone the repository and run from its root.

```sh
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
```

The starter needs no external packages or downloaded data.

## Planned features

- PDF extraction
- semantic search
- RAG
- paper summarization
- cross-paper comparison
- citation-backed answers
- unsupported-claim evaluation

## Development roadmap

1. Document dataset access and create a reproducible split.
2. Implement and evaluate the baseline pipeline.
3. Compare proposed methods and record limitations.
4. Publish reproducible findings and a demo after validation.

## Evaluation metrics

Create answerable and unanswerable questions. Measure retrieval recall@k, citation support and precision, unsupported claims, and abstention quality. Split by document.

## Limitations

The starter accepts extracted page text. PDF ingestion, embeddings, the LLM, and hallucination evaluation are roadmap items.

## Future improvements

A reproducible assistant that returns traceable passages alongside answers and flags evidence gaps. Reduces literature-review friction for students and researchers while preserving primary-source verification.
