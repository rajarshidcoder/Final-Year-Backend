# FastAPI Template

This repository is a reusable FastAPI project template containing a standard project layout, example modules, async SQLAlchemy setup, and Alembic migration support.

## What this is

- A minimal, opinionated FastAPI starter with async SQLAlchemy (`asyncpg`) and Alembic migrations.
- Includes example module `example` demonstrating models, schemas, services, and routers.

## Prerequisites

- Python 3.10+
- PostgreSQL (or a hosted Postgres-compatible service)
- Git (optional)

## Get started (local)

1. Clone the repo and change to the project directory:

```powershell
cd "..\FastAPI demo"
```

2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\activate        # cmd
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

## Configure environment

- Copy the sample env file and edit values:

```powershell
copy .env_sample .env
# then edit .env to set DB credentials and APP_NAME
```

- Required values in `.env` (example already in `.env_sample`):
  - `APP_NAME`
  - `DB_HOST`
  - `DB_PORT`
  - `DB_USER`
  - `DB_PASSWORD`
  - `DB_NAME`
  - `DATABASE_URL` (e.g. `postgresql+asyncpg://user:pass@host:5432/dbname?ssl=require`)

Important: Ensure the password and the one embedded in `DATABASE_URL` match if both are present.

## Run Alembic migrations

This template uses async SQLAlchemy and an Alembic `env.py` configured for async engines.

1. Generate initial migration (autogenerate models -> migration file):

```powershell
alembic revision --autogenerate -m "init"
```

2. Apply migrations to the database:

```powershell
alembic upgrade head
```

Notes:

- Run these commands from the project root directory so Alembic can import the `app` package.
- If you see `ModuleNotFoundError: No module named 'app'`, confirm your current working directory is the project root.

## Run the FastAPI app

Start the development server with Uvicorn from the project root:

```powershell
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

- Open Swagger UI: `http://127.0.0.1:8000/docs`
- Open ReDoc: `http://127.0.0.1:8000/redoc`
- Open OpenAPI JSON: `http://127.0.0.1:8000/openapi.json`

---

File references:

- Alembic config: `alembic/env.py` and `alembic.ini`
- App entrypoint: `app/main.py`
- Example routes: `/api/v1/example`