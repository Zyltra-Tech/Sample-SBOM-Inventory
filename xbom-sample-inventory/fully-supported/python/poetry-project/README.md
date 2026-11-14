# XBOM Sample: Poetry Web API Application

A sample Python web API built with FastAPI and managed by Poetry.
This project is a test fixture for the XBOM SBOM Engine.

## Purpose

Tests the XBOM scanner's ability to extract dependencies from:

- `pyproject.toml` — Poetry project definition with dependency groups
- `poetry.lock` — Resolved lockfile with transitive dependencies and hashes

## Key Test Cases

### Poetry-Specific Features

- **Extras dependencies**: `uvicorn = {version = "^0.25.0", extras = ["standard"]}` — tests that the scanner detects extras syntax
- **Dependency groups**: `[tool.poetry.group.dev.dependencies]` — tests dev/prod separation
- **Lockfile resolution**: `poetry.lock` contains resolved transitive deps with exact versions and hashes
- **Python version constraint**: `python = "^3.10"` — metadata constraint

### Transitive Dependencies

The lockfile includes transitive dependencies such as:

| Package | Version | Brought In By |
|---------|---------|---------------|
| starlette | 0.32.0 | fastapi |
| anyio | 3.7.1 | starlette |
| sniffio | 1.3.0 | anyio |
| idna | 3.6 | anyio, httpx |
| typing-extensions | 4.9.0 | pydantic, fastapi |
| annotated-types | 0.6.0 | pydantic |

## Dependencies

### Production

| Package | Version | Notes |
|---------|---------|-------|
| fastapi | ^0.108.0 | Web framework |
| uvicorn | ^0.25.0 | ASGI server (with `standard` extras) |
| sqlalchemy | ^2.0.23 | ORM / database toolkit |
| pydantic | ^2.5.3 | Data validation |
| httpx | ^0.26.0 | Async HTTP client |

### Development

| Package | Version |
|---------|---------|
| pytest | ^7.4.3 |
| pytest-asyncio | ^0.23.2 |
| ruff | ^0.1.9 |
| coverage | ^7.4.0 |

## File Structure

```
poetry-project/
├── README.md
├── pyproject.toml          # Poetry project definition
├── poetry.lock             # Resolved lockfile
└── src/
    └── app/
        ├── main.py          # FastAPI application (fastapi, uvicorn)
        ├── models.py        # Data models (sqlalchemy, pydantic)
        └── client.py        # External API client (httpx)
```

## Note

This is a **sample fixture** for SBOM testing. The code is illustrative and is
not intended to be executed as a real application.
