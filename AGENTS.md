# Repository Guidelines

## Project Structure & Module Organization
`app.py` is the entrypoint for the end-to-end RAG demo: load a document, chunk it, embed it, store vectors, and answer queries. Core modules are split by responsibility: `loaders/` for file ingestion, `chunkers/` for text splitting, `embeddings/` for sentence-transformer wrappers, `vectordb/` for Chroma persistence, `router/` for retrieval gating, and `llm/` for generation. Sample input lives in `data_sample/`. `chroma_db/` contains generated local vector data and should be treated as runtime state, not hand-edited source.

## Build, Test, and Development Commands
Create an isolated environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Run the demo locally with:

```bash
python app.py
```

This starts the interactive question loop. If you change the source document, clear or recreate `chroma_db/` so stale embeddings do not affect results.

## Coding Style & Naming Conventions
Follow existing Python style: 4-space indentation, simple classes, and one responsibility per module. Use `PascalCase` for classes (`BasicChunker`, `ChromaStore`) and `snake_case` for variables, functions, and filenames. Keep wrappers thin and explicit; avoid hiding model names, thresholds, or storage paths deep in logic. Add brief comments only where behavior is non-obvious.

## Testing Guidelines
There is no committed test suite yet. For new work, add `pytest` tests under a top-level `tests/` directory and name files `test_*.py`. Focus on deterministic units first: chunk boundaries, loader output, router decisions, and vector store integration seams. Before opening a PR, run the app manually with a sample `.txt` or `.pdf` and verify both normal chat and retrieval paths.

## Commit & Pull Request Guidelines
Git history is not available in this workspace, so no repository-specific commit convention could be inferred. Use short, imperative commit messages such as `Add PDF loader error handling` or `Refactor Chroma search wrapper`. PRs should include a clear summary, any setup or data-reset steps, and terminal output or screenshots when behavior changes are user-visible.

## Security & Configuration Tips
Do not hardcode secrets or private document paths. Keep model names, file paths, and thresholds configurable where possible. Avoid committing generated caches such as `__pycache__/`, notebook checkpoints, or local Chroma artifacts unless the change explicitly updates sample data.
