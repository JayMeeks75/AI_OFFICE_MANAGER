# doc-preperation — Summary

**What this is:** An intended local RAG document pipeline: drop files in an inbox,
extract/clean/chunk/embed them into a vector store, then query via hybrid
(vector + BM25) search feeding a local Ollama LLM. In practice it's a **half-built
prototype** — several modules are well-written in isolation, but the pieces don't
wire together, and two different generations of the project (different naming
conventions) are mixed in the same directory.

## Tech stack (intended)
Python 3.13, `chromadb` (vector DB), `sentence-transformers`
(`all-MiniLM-L6-v2`), `rank_bm25` (hybrid search), `pdfplumber` + `python-docx` +
`beautifulsoup4` (multi-format loading), Ollama (`llama3`) via local HTTP.

## What actually works vs. what's broken
- **`main.py` is empty (0 bytes)** — no real entry point exists.
- **`how_to_deploy.txt` is also empty** — the deployment instructions the folder
  implies don't exist.
- `config.py` assumes a `DOC_RAG_SYSTEM/` subfolder layout (`INBOX`, `PROCESSED`,
  `FAILED`, `vector_store/chroma_db`) that **doesn't exist** — the real data folders
  are lowercase and at the project root (`inbox/`, `cleaned/`, `failed/`,
  `processed/`), a different layout entirely.
- `injest.py` (ingestion entry point) imports two modules that don't exist
  (`core.cleaner`, `core.hasher`) and has a stray tab/space-mixed indentation block
  that would raise a `TabError`. **Cannot run as-is.**
- `query.py` — the cleanest file in the project (Ollama check, hybrid search,
  context building, chat loop) — but imports `rag.context_builder`, and **no `rag/`
  folder exists anywhere**. **Cannot run as-is.**
- `core/ollama_client.py`, `core/loader.py`, `core/has_utils.py`, `core/chunker.py`,
  `search/hybrid_engine.py` — all genuinely complete, well-written modules on their
  own, just not wired into a working whole.
- `core/logger.py` contains **two entire competing logger implementations**
  concatenated in the same file (copy-paste without cleanup).
- Duplicate/redundant text-normalization logic exists in both `core/normalizer.py`
  and inside `core/chunker.py`.
- `install.py` is a stale scaffold generator for an **older, abandoned project
  variant** (`DOCUMENT_PREP`) — running it would not produce a working system.
- `test.py` and `verification_test.py` both reference functions/modules that don't
  exist or are corrupted (the latter appears to be two draft scripts accidentally
  concatenated mid-line) — neither would run successfully.

## Data folders
- `inbox/` — one real unprocessed file: `Scan.pdf` (~9.9 MB).
- `cleaned/`, `failed/` — empty.
- `processed/` — contains a misplaced `cleaner.py` (should be under `core/`) and a
  stray extension-less empty file named `embedder`.
- Nothing has ever successfully run through this pipeline — `Scan.pdf` still sits
  unprocessed.

## State
Not currently runnable end-to-end. Several solid building blocks exist, but every
entry point is either empty or has broken imports, and the project has clearly been
rewritten more than once without cleanup.
