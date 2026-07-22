A FastAPI-based Todo application intended for learning and small demos. It provides user registration and authentication, CRUD for todos, server-side rendered templates, static assets, SQLAlchemy models with Alembic migrations, and test coverage using `pytest`.

### Tech Stack
* **Framework** - Python 3 / FastAPI
* **ORM** - SQLAlchemy ORM with Alembic migrations
* **Frontend** - Jinja2 server-side templates
* **Database** - PostgreSQL / MySQL-compatible DB drivers (`psycopg2-binary`, `PyMySQL`)
* **Authentication** - `passlib`, `python-jose`, and OAuth2 password flow
* **Testing** - `pytest` and `pytest-asyncio`

---

### Project Structure (important files)
| File | Purpose |
|------|---------|
| `main.py` | application entrypoint and routers included.
| `requirements.txt` | pinned Python dependencies.
| `alembic.ini` and `db/alembic/` | DB migrations.
| `routers/`, `models/`, `schemas/`, `services/` | main app layers to inspect for changes.
| `test/` | pytest tests covering auth, todos and users.

---

### Quick Start
- Start fastapi: `source /FastAPI/fastepienv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`
- Run dev server: `uvicorn TodoApp.main:app --reload` (module: `TodoApp.main:app`)
- Run tests: `pytest -q`