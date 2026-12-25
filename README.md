# Task Manager API

A REST API for managing tasks and users, built with FastAPI, SQLAlchemy, and SQLite. Tasks can optionally be assigned to users and include a completion status, priority, and due date.

## Features

- Create, read, update, and delete tasks
- Create, read, update, and delete users
- Assign tasks to users and list a user's tasks
- Validate task titles, priorities, dates, and user references
- Automatically mark tasks containing "urgent" as high priority unless a priority is provided
- Interactive API documentation with Swagger UI and ReDoc

## Requirements

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/) for dependency management

## Run locally

```bash
git clone https://github.com/MedhatMk/Task-Manager.git
cd Task-Manager
uv sync
uv run alembic upgrade head
uv run uvicorn app.main:app --reload
```

The API is available at <http://127.0.0.1:8000>. By default, SQLite stores data in `tasks.db` in the project directory. To change the SQLite database file, set `DATABASE_URL` before running the migration and server:

```bash
export DATABASE_URL="sqlite:///./tasks.db"
```

Open <http://127.0.0.1:8000/docs> for Swagger UI or <http://127.0.0.1:8000/redoc> for ReDoc.

## Run with Docker Compose

The Compose configuration uses an external Docker volume for persistent database storage. Create it once, then build and start the API:

```bash
docker volume create task-manager-data
docker compose build
docker compose run --rm api uv run alembic upgrade head
docker compose up
```

The API will be available at <http://localhost:8000>.

## API endpoints

Request and response bodies use JSON where applicable.

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/tasks/` | List tasks |
| `POST` | `/tasks/` | Create a task |
| `GET` | `/tasks/{task_id}` | Get a task |
| `PATCH` | `/tasks/{task_id}` | Update a task |
| `DELETE` | `/tasks/{task_id}` | Delete a task |
| `GET` | `/users/` | List users |
| `POST` | `/users/` | Create a user |
| `GET` | `/users/{user_id}` | Get a user |
| `PATCH` | `/users/{user_id}` | Update a user |
| `DELETE` | `/users/{user_id}` | Delete a user |
| `GET` | `/users/{user_id}/tasks` | List a user's tasks |

Example: create a task (optionally provide an existing `user_id`):

```bash
curl -X POST http://127.0.0.1:8000/tasks/ \
  -H "Content-Type: application/json" \
  -d '{"title":"Prepare release","description":"Review the checklist","due_date":"2026-12-31"}'
```

Task priority can be `high` or `normal`. If omitted, a task with "urgent" in its title gets `high` priority; all other tasks default to `normal`. Dates use the `YYYY-MM-DD` format.

## Tests

```bash
uv run python -m pytest
```

## Database migrations

Apply the latest schema:

```bash
uv run alembic upgrade head
```

Generate a migration after changing the SQLAlchemy models:

```bash
uv run alembic revision --autogenerate -m "describe the schema change"
```
