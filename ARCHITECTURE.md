# ISRA Architecture

ISRA is being moved toward a hexagonal architecture.

## Layers

- `isra/domain`: business rules that do not depend on Flask, SQLite, HTTP, sessions, or files.
- `isra/application`: use cases that coordinate domain rules through ports.
- `isra/infrastructure`: adapters for external details such as SQLite and uploaded files.
- `app.py`: Flask HTTP adapter. It receives requests, calls application use cases, and renders templates.

## Current Ports And Adapters

The import workflow is the first extracted vertical slice.

- Domain rules:
  - `isra/domain/constants.py`
  - `isra/domain/imports.py`
- Use case:
  - `isra/application/imports.py`
- Outbound adapters:
  - `isra/infrastructure/files.py`
  - `isra/infrastructure/sqlite/imports_repository.py`
  - `isra/infrastructure/sqlite/database.py`

## Direction

Future refactors should move each workflow in small vertical slices:

1. Extract pure rules to `domain`.
2. Extract orchestration to `application`.
3. Hide SQL behind an infrastructure repository.
4. Keep Flask routes thin in `app.py` or split them into web blueprints later.

This keeps URLs and templates stable while reducing coupling to Flask and SQLite.
