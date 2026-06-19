# Task Manager API

A production-ready REST API for managing personal tasks, built with FastAPI and JWT authentication.

![Python](https://img.shields.io/badge/Python-3.11+-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.111+-green)
![License](https://img.shields.io/badge/License-MIT-green)

## Features

- **JWT Authentication** — register, login, protected endpoints
- **Full CRUD** — create, read, update, delete tasks
- **Filtering & Pagination** — filter by status/priority, paginate results
- **Auto-generated Swagger UI** — interactive API docs at `/docs`
- **SQLite** — zero-config local database via SQLAlchemy ORM
- **Input Validation** — Pydantic v2 schemas with type enforcement

## Quickstart

```bash
# 1. Clone
git clone https://github.com/Sota0911/fastapi-task-api.git
cd fastapi-task-api

# 2. Install
pip install -r requirements.txt

# 3. Run
uvicorn app.main:app --reload
```

Open **http://localhost:8000/docs** — interactive Swagger UI.

## API Endpoints

### Auth
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/auth/register` | Create a new user |
| POST | `/auth/login` | Get JWT access token |

### Tasks (requires Bearer token)
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks/` | List tasks (filterable, paginated) |
| POST | `/tasks/` | Create a task |
| GET | `/tasks/{id}` | Get a single task |
| PATCH | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## Usage example

```bash
# Register
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username": "alice", "email": "alice@example.com", "password": "secret123"}'

# Login → get token
curl -X POST http://localhost:8000/auth/login \
  -d "username=alice&password=secret123"

# Create a task
curl -X POST http://localhost:8000/tasks/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy groceries", "priority": "high"}'

# Filter tasks
curl "http://localhost:8000/tasks/?status=todo&priority=high" \
  -H "Authorization: Bearer <token>"
```

## Task schema

```json
{
  "title": "string",
  "description": "string (optional)",
  "status": "todo | in_progress | done",
  "priority": "low | medium | high",
  "due_date": "ISO 8601 datetime (optional)"
}
```

## Run tests

```bash
pytest tests/ -v
```

## Tech stack

| Layer | Library |
|-------|---------|
| Framework | FastAPI |
| ORM | SQLAlchemy 2.0 |
| Database | SQLite |
| Auth | python-jose (JWT) + passlib (bcrypt) |
| Validation | Pydantic v2 |
| Server | Uvicorn |
| Testing | pytest + httpx |

## License

MIT
