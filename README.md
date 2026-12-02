# Wheels Parsing App

A web app that collects car announcement data (views, favorites, price) from **auto.ria.com**, enriches every car with its wheel specifications (PCD, radius, ET, width) from **api.wheel-size.com**, and provides statistics and an AI chat on top of the collected data.

## Architecture

| Component | Tech | Port |
|---|---|---|
| `frontend/` | Next.js 15 (App Router), React 19, MUI, material-react-table | 3000 (80 in Docker) |
| `backend/` | FastAPI, Celery, SQLAlchemy/SQLModel, Redis | 8010 |
| Postgres | `postgres:17.2` | 5432 |
| Redis | `redis/redis-stack` (broker + pub/sub + result backend) | 6379 |
| PgAdmin | `dpage/pgadmin4` (dev convenience) | 10200 |

### Backend

- **API (`backend/src/main.py`)** — FastAPI app:
  - `POST /start-parsing` — enqueues Celery parsing tasks (brand/model, page range, duration); `POST /tasks/{task_id}/stop` revokes a running task.
  - `GET /sse` — Server-Sent Events stream; new car activities are pushed to the client via the Redis `sse:general` channel.
  - `GET /v2/actual-car-activities` — latest activities (car, wheel specs, views, favorites, price).
  - `GET /v2/cars/brands-and-models` — brands/models collected so far.
  - `GET /statistics/average-views` — average/max views grouped by PCD / radius / ET range.
  - `GET /statistics/announcements-amount` — announcement count per brand (new / used).
  - `POST /v2/ai-reporter/chat` and `POST /v2/connect-to-ollama` — streaming AI chat backed by an Ollama server (`backend/src/ai_reporter/`).
- **Parsing (`backend/src/tasks/parser.py`)** — Celery workers iterate over pages of RIA search results, fetch announcement details and activity statistics, fetch wheel specs from the wheel-size API, and upsert everything into Postgres.
- **External services** — `backend/src/auto_ria/` (RIA API client) and `backend/src/wheel_size/` (wheel-size API client).
- **DB (`backend/src/db/`)** — SQLModel models; `new_models.py` is the active schema, `public_models.py` holds public response schemas.

### Frontend

- `/cars/actual-car-activities` — main page (redirect target of `/`): live-updating table of car activities via the SSE endpoint, with CSV/XLSX export.
- `/cars/statistics` — charts of collected statistics.
- `/cars/ai-agent-chat` — chat UI for the Ollama-powered AI reporter (markdown rendering).

## Getting started

Prerequisites: Docker + Docker Compose, a RIA API key (`developers.ria.com`), a wheel-size.com API key.

1. Prepare secrets:
   - `db_password.txt` — Postgres password (Docker secret, referenced by `docker-compose.yml`; must exist at the repo root).
   - `backend/backend.prod.env` — backend environment (see variable list below).
   - `pgadmin.prod.env` — PgAdmin email/password.
2. Start everything:

   ```bash
   docker compose up --build
   ```

3. Open the app:
   - Frontend: `http://localhost` (port 80)
   - API: `http://localhost:8010` (Swagger at `/docs`)
   - PgAdmin: `http://localhost:10200`

### Required environment variables (backend)

| Variable | Description |
|---|---|
| `AUTO_RIA_API_KEY`, `AUTO_RIA_USER_ID` | RIA API credentials |
| `AUTO_RIA_BASE_URL` | e.g. `https://auto.ria.com` |
| `AUTO_RIA_BASE_API_URL` | e.g. `https://developers.ria.com` |
| `WHEEL_SIZE_USER_KEY` | wheel-size.com API key |
| `WHEEL_SIZE_BASE_API_URL` | e.g. `https://api.wheel-size.com/v2` |
| `ORIGIN` | CORS origin (frontend URL) |
| `REDIS_URL` | e.g. `redis://redis:6379` |
| `POSTGRES_HOST/PORT/USER/DB` | Postgres connection |
| `POSTGRES_PASSWORD_FILE` | path to the Postgres password file |

The frontend build takes `NEXT_PUBLIC_API_ORIGIN` as a build arg (see `docker-compose.yml`).

## Repository layout

```
backend/
  src/
    main.py          # FastAPI app entry point
    config.py        # env loading, Redis clients, logging
    celery_app.py    # Celery instance
    tasks/           # Celery tasks (parser, handlers)
    auto_ria/        # auto.ria.com API client
    wheel_size/      # wheel-size.com API client
    ai_reporter/     # Ollama gateway + AI chat logic
    db/              # DB engine, models, public schemas
  backend.prod.env   # prod env (gitignored secrets)
frontend/
  src/app/
    cars/actual-car-activities/
    cars/statistics/
    cars/ai-agent-chat/
docker-compose.yml
```

## Development

- Backend: `pip install -r backend/requirements.txt`, then run `uvicorn backend.src.main:app` (from the repo root) and a Celery worker: `celery -A backend.src.celery_app.app worker`.
- Frontend: `cd frontend && yarn install && yarn dev` → `http://localhost:3000`.
- Tests: `cd backend && python -m pytest` (see `backend/tests/`).
- Lint (frontend): `yarn lint`.

A devcontainer configuration is provided in `.devcontainer/` for working inside a container.

## Notes

- `db_password.txt` is gitignored and must be created locally.
- Celery uses Redis DB 0 as both broker and result backend; the `sse:general` Redis channel carries live activity events to the frontend.
