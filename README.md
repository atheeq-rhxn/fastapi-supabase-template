# FastAPI Supabase Template

A template for building FastAPI applications with Supabase authentication and PostgreSQL database using SQLModel and Alembic.

## Features

- FastAPI with automatic OpenAPI docs
- Supabase authentication (signup/login)
- PostgreSQL database with SQLModel ORM
- Alembic for database migrations
- CORS support
- Pydantic schemas for request/response validation

## Setup

1. Clone or copy this template.

2. Install dependencies:
   ```bash
   uv sync
   ```

3. Copy `.env.example` to `.env` and fill in your Supabase and PostgreSQL credentials:
   ```bash
   cp .env.example .env
   ```

4. Run database migrations:
    ```bash
    uv run alembic upgrade head
    ```

5. Start the server:
    ```bash
    uv run uvicorn main:app --reload
    ```

## API Endpoints

- `GET /health` - Health check
- `POST /api/v1/auth/signup` - User signup
- `POST /api/v1/auth/login` - User login

## Project Structure

```
template/
├── main.py                 # FastAPI app entry point
├── pyproject.toml          # Project dependencies
├── .env.example            # Environment variables template
├── alembic.ini             # Alembic configuration
├── src/
│   ├── api/
│   │   └── router.py       # Main API router
│   ├── core/
│   │   ├── config.py       # App configuration
│   │   └── db.py           # Database setup
│   ├── models/
│   │   ├── base.py         # Base model
│   │   └── user.py         # User model
│   ├── routers/
│   │   └── auth.py         # Auth endpoints
│   ├── schemas/
│   │   └── auth.py         # Auth schemas
│   ├── services/
│   │   └── auth.py         # Auth services
│   └── alembic/
│       ├── env.py          # Alembic environment
│       └── script.py.mako  # Migration template
```

## Development

- Run tests: (add your test commands)
- Lint: (add linting commands)
- Format: (add formatting commands)

## UV Commands

This project uses UV for dependency management. Common commands:

- Install dependencies: `uv sync`
- Run the app: `uv run --env-file .env uvicorn main:app --reload`
- Check current migration status: `uv run --env-file .env alembic current`
- Apply all pending migrations: `uv run --env-file .env alembic upgrade head`
- Downgrade to previous migration: `uv run --env-file .env alembic downgrade -1`
- Create new migration: `uv run --env-file .env alembic revision --autogenerate -m "message"`
- Show migration history: `uv run --env-file .env alembic history`
- Add a dependency: `uv add <package>`
- Remove a dependency: `uv remove <package>`
- Update dependencies: `uv sync --upgrade`
