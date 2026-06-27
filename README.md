# Agentic Podcast

Monorepo for an agentic podcast workflow and its Python MCP server.

## Layout

- `workflow/`: workflow orchestration Python package.
- `mcp_server/`: Python MCP server package. This is not a separate Node.js project.
- `prompts/`: prompt templates and prompt assets.
- `k8s/`: Kubernetes manifests.
- `tests/`: shared test suite.

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pre-commit install
```

Run checks:

```bash
ruff check .
black --check .
mypy
pytest
```

## Branching Strategy

- `main`: production-ready branch.
- `staging`: integration branch for release candidates.
- `feature/*`: feature branches created from `staging` and merged back via pull request.
- `hotfix/*`: urgent fixes created from `main` and merged back into both `main` and `staging`.
