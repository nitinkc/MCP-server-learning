# MCP Enterprise Learning Site

This repository provides a Python MCP server and a complete MkDocs Material learning site.

The documentation is organized as a progressive path, so you can start with fundamentals and then move toward production-grade patterns.

## Documentation status

[![Docs CI](https://img.shields.io/badge/docs-CI%20enabled-blue)](.github/workflows/docs.yml)

Documentation is built by GitHub Actions in `.github/workflows/docs.yml` and validated with `mkdocs build`.

## What this project covers

- MCP architecture and request lifecycle
- Tool registration and routing design
- Memory and retrieval strategy for context quality
- Observability, security, and reliability for enterprise workloads

## Documentation layout

- `docs/index.md`: home page and audience-based navigation
- `docs/GETTING_STARTED.md`: prerequisites and reading paths
- `docs/01-fundamentals/`: deep dives with diagrams and interview prep
- `docs/02-intermediate/` and `docs/03-advanced/`: structured implementation guides
- `docs/reference/`: quick lookup, commands, and interview Q and A

## Run the documentation site

```bash
pip install -r requirements.txt
mkdocs serve
```

Open `http://127.0.0.1:8000` to browse locally.

## Existing server code

The FastAPI service and MCP building blocks are available in `src/`:

- `src/api/server.py`
- `src/core/engine.py`
- `src/llm/router.py`
- `src/memory/store.py`
- `src/observability/tracer.py`
