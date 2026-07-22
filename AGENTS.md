# AGENTS — AI agent instructions for this repository

Project Description
- This repository is a simple FastAPI-based Todo application intended for learning and small demos. It provides user registration and authentication, CRUD for todos, server-side rendered templates, static assets, SQLAlchemy models with Alembic migrations, and test coverage using `pytest`.

Purpose
- Help AI coding agents get productive quickly with this FastAPI Todo app.

Tech Stack
- Python 3 / FastAPI
- SQLAlchemy ORM with Alembic migrations
- Jinja2 server-side templates
- PostgreSQL / MySQL-compatible DB drivers (`psycopg2-binary`, `PyMySQL`)
- Authentication with `passlib`, `python-jose`, and OAuth2 password flow
- Testing with `pytest` and `pytest-asyncio`

Quick Start
- Start fastapi: `source /FastAPI/fastepienv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`
- Run dev server: `uvicorn TodoApp.main:app --reload` (module: `TodoApp.main:app`)
- Run tests: `pytest -q`

Database & Migrations
- Configured env vars: `DATABASE_URL`, `SECRET_KEY` (see `core/config.py`).
- Alembic is available: use `alembic upgrade head` to apply migrations (`alembic.ini` at repo root).
- Note: `Base.metadata.create_all(bind=engine)` is called in `main.py` to create tables in simple dev setups.

Project Structure (important files)
- `main.py` — application entrypoint and routers included.
- `requirements.txt` — pinned Python dependencies.
- `alembic.ini` and `db/alembic/` — DB migrations.
- `routers/`, `models/`, `schemas/`, `services/` — main app layers to inspect for changes.
- `test/` — pytest tests covering auth, todos and users.

What agents should do first
- Run tests (`pytest`) to see current failing tests and baseline behavior.
- Read `main.py` and `core/config.py` before making DB or config changes.
- Prefer small, focused edits and run related tests locally.

Conventions & notes
- Keep changes minimal and follow existing module layout (`routers`, `services`, `schemas`).
- Link to existing documentation or files rather than copying large blocks.

If you modify behavior that affects persistence or auth
- Update or add migrations under `db/alembic/versions/` and run `alembic revision --autogenerate -m "desc"`.
- Ensure `SECRET_KEY` and token settings remain consistent with `core/security.py`.

Useful links
- Project entry: `main.py`
- Dependencies: `requirements.txt`
- Migrations: `alembic.ini` and `db/alembic/`
- Tests: `test/`
