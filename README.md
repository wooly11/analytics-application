# Analytics Application

A hockey analytics web app. FastAPI + PostgreSQL backend, React + TypeScript frontend.

## Stack
- Backend: FastAPI, SQLAlchemy, Alembic, PostgreSQL (Docker)
- Frontend: React, TypeScript, Vite, Tailwind CSS, shadcn/ui, TanStack Query

## Running locally
```bash
cp .env.example .env                 # then edit the password
docker compose up -d db
cd backend && uv sync && uv run alembic upgrade head
uv run uvicorn app.main:app --reload
# in a second terminal
cd frontend && npm install && npm run dev
```
Frontend: http://localhost:5173, API docs: http://localhost:8000/docs