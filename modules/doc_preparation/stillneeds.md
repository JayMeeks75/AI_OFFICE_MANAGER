# doc-preperation — Still Needs

- **Pick one folder layout and make `config.py` match it.** Either move the real
  data folders (`inbox/`, `cleaned/`, `failed/`, `processed/`) under a
  `DOC_RAG_SYSTEM/` root as `config.py` expects, or update `config.py`/
  `search/hybrid_engine.py` to point at the real root-level folders.
- **Fix `injest.py`'s broken imports** — `from core.cleaner import clean_text` and
  `from core.hasher import file_hash` don't exist. The real cleaner is at
  `processed/cleaner.py` (wrong location — should move to `core/`), and hashing
  lives in `core/has_utils.py` as `hash_file()`/`hash_text()` (different name than
  imported). Also remove the stray tab-indented block that would raise a `TabError`.
- **Fix `query.py`'s broken import** — `from rag.context_builder import
  build_context` has no matching `rag/` folder anywhere.
- **Write a real `main.py`** — currently empty; there's no single entry point tying
  ingestion and query together.
- **Write `how_to_deploy.txt`** — currently empty despite being the one file meant
  to document deployment.
- **Clean up `core/logger.py`** — two competing logger implementations are
  concatenated in one file; keep one.
- **Consolidate normalization logic** — duplicated between `core/normalizer.py` and
  `core/chunker.py`.
- **`core/vector_manager.py` is missing `count()`/`reset()`** that `test.py`/
  `verification_test.py` expect, and calls `client.persist()`, an API removed in
  newer Chroma versions — check installed `chromadb` version compatibility.
- **Delete or replace `install.py`** — it scaffolds an old, abandoned variant
  (`DOCUMENT_PREP`) that doesn't match the current code at all.
- **Fix or rewrite `test.py` and `verification_test.py`** — both reference
  nonexistent functions/wrong signatures; `verification_test.py` looks like two
  draft scripts accidentally pasted together and isn't valid Python as-is.
- Remove stray empty files: `New Python File.py` (x2), the `.lnk` shortcut sitting
  next to `search/__init__.py`, the extension-less `embedder` file, and the likely
  typo'd `oroicesing/` folder (probably meant "processing," duplicates `processed/`).
- No `requirements.txt` committed.
- No secrets found. One real document (`inbox/Scan.pdf`) is waiting, unprocessed.
