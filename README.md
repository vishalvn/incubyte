# Salary Management Tool

Minimal yet usable HR salary management application for an organization with 10,000 employees.

## Stack

- Backend: FastAPI, SQLAlchemy, SQLite
- Frontend: React, TypeScript, Vite, Material UI
- Tests: Pytest + FastAPI TestClient
- Seed data: deterministic batch insert using first_names.txt and last_names.txt

## Product framing

The HR Manager needs a fast employee management console and reliable compensation insights by country and job title. The application focuses on operational HR workflows first: CRUD, search, pagination, and salary analytics.

## Run locally

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python scripts/seed.py --count 10000 --truncate --batch-size 1000
uvicorn app.main:app --reload
```

API runs at `http://localhost:8000`.
Swagger docs: `http://localhost:8000/docs`.

### Frontend

```bash
cd frontend
npm install
npm run dev
```

UI runs at `http://localhost:5173`.

## Run tests

```bash
cd backend
pytest -q
```

## API summary

- `POST /employees` — create employee
- `GET /employees` — list employees with pagination and filters
- `GET /employees/{id}` — view employee
- `PATCH /employees/{id}` — update employee
- `DELETE /employees/{id}` — delete employee
- `GET /insights/country/{country}` — min, max, average salary by country
- `GET /insights/country/{country}/job-title/{job_title}` — salary insight by job title within country
- `GET /insights/dashboard` — overall HR dashboard metrics
- `GET /lookups` — dropdown values for UI

## Suggested deployment

- Backend: Render/Railway/Fly.io using `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- Frontend: Vercel/Netlify with `VITE_API_BASE_URL` pointing to backend URL
- Database: SQLite is acceptable for the assessment. For production, move to Postgres.

## Suggested commit history

1. `chore: initialize backend and frontend project structure`
2. `feat: add employee data model and CRUD APIs`
3. `feat: add salary insight endpoints`
4. `feat: add deterministic 10000 employee seed script`
5. `feat: build React HR console with employee CRUD and insights`
6. `test: add API tests for employee lifecycle and salary insights`
7. `docs: add architecture notes, AI usage notes, and deployment guide`
