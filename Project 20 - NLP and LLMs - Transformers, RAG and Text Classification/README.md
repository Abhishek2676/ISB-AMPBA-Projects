# NLP and LLMs — Transformers, RAG, and Text Classification

**Term:** Term 4 · **Subject:** NLP and LLMs

## Situation / Objective
A multi-part group assignment covering transformer-based text classification and retrieval-augmented generation (RAG) built over Wikipedia pages of India's Prime Ministers.

## Task
- Fine-tune/apply a transformer for a text classification task.
- Build a baseline RAG index over PM Wikipedia pages using LlamaIndex, then evaluate and improve its retrieval quality.

## Actions
- Built a Hugging Face-style dataset and tokenization pipeline for the classification task.
- Downloaded and cleaned Wikipedia pages for all Indian Prime Ministers, wrapped them as LlamaIndex documents, embedded them with BAAI/bge-small-en-v1.5, and indexed with a VectorStoreIndex queried via Llama-3.1-8B-Instant (Groq).
- Evaluated RAG answer quality (e.g., Jaccard similarity distributions, per-PM accuracy) and iterated to an improved version.

## Results / Summary
A working transformer classification pipeline and a functioning RAG system over the PM Wikipedia corpus, with measurable retrieval/answer-quality improvements between the baseline and improved versions (see the accuracy and error-type comparison plots).

## Repository contents
- `Submission/transformer_text_classification.ipynb` — transformer classification.
- `Submission/rag_baseline_pm_wikipedia.ipynb`, `rag_improved_pm_wikipedia.ipynb` — baseline and improved RAG.
- `Submission/web_scraping_espn_cricket_to_sqlite.ipynb` — scrapes ESPN Cricinfo scorecards into a SQLite database.
- `Submission/text_to_sql_llamaindex_groq.ipynb` — natural-language querying over that database via LlamaIndex + Groq.
- `Submission/*.png` — accuracy and error-analysis plots.
- `storage_pm/` — the persisted LlamaIndex vector store.

> **Note:** A live Groq API key that was hardcoded in q3b.ipynb has been redacted — please rotate that key on the Groq console if you haven't already, since it was exposed in the original file. Group assignment — teammates' names/PGIDs redacted.

