# RPS Arena

A full-stack Rock Paper Scissors game built with React, Django REST Framework and PostgreSQL. RPS-001 lets an anonymous browser play repeated rounds against the computer. Django chooses the computer move, applies the rules and saves each match.

## Stack

- Frontend: React, Vite, JavaScript, Tailwind CSS and Axios
- Backend: Python, Django, Django REST Framework and django-cors-headers
- Database: PostgreSQL through Psycopg

## Features

- [x] RPS-001 - Play Game
- [ ] RPS-002 - Match History
- [ ] RPS-003 - Game Statistics
- [ ] RPS-004 - Final Testing and Deployment

## Setup and run

### Backend

Create a PostgreSQL database and user, then configure the ignored `backend/.env` file using `backend/.env.example`. Install the existing dependencies and start Django:

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env # only if .env does not already exist
python manage.py migrate
python manage.py runserver 8001
```

### Frontend

In a separate terminal:

```powershell
cd frontend
npm ci
Copy-Item .env.example .env # only if .env does not already exist
npm run dev
```

Open http://localhost:5173. The frontend calls the backend using `VITE_API_BASE_URL` from `frontend/.env`. Existing CORS settings allow the local Vite origins.

## Play Game API

`POST http://127.0.0.1:8001/api/play/` accepts JSON:

```json
{
  "player_id": "550e8400-e29b-41d4-a716-446655440000",
  "player_choice": "rock"
}
```

The API returns HTTP 201 with the persisted match. Choice and result values are lowercase.

```json
{
  "id": 1,
  "player_id": "550e8400-e29b-41d4-a716-446655440000",
  "player_choice": "rock",
  "computer_choice": "scissors",
  "result": "win",
  "created_at": "2027-01-02T09:30:00Z"
}
```

Missing or invalid `player_id` and missing or unsupported `player_choice` return HTTP 400 with standard DRF field errors. Other methods return HTTP 405. `GET /api/health/` remains available.

The `game_match` table stores the UUID player identifier, both choices, result and creation timestamp. `player_id` is indexed. The browser creates a UUID once and stores it in localStorage so future rounds use the same anonymous identifier. No account or authentication is required.

## Backend design

- `game/models.py` defines `Match`, choice/result enums, database constraints and newest-first ordering.
- `game/serializers.py` validates the incoming UUID and choice separately from the read-only match response.
- `game/services.py` picks the computer move, calculates the outcome and writes a match through Django ORM.
- `game/views.py` handles HTTP input/output; `game/urls.py` routes `/api/play/` and preserves health.
- `game/admin.py` exposes read-only match records.

The migration translates the model definition into database schema changes. Run `python manage.py makemigrations game` when model changes require a new migration, then `python manage.py migrate` to apply it. Django ORM maps Python model operations to SQL.

## Learning notes

This endpoint is a REST API resource action using HTTP POST because it creates a match. The request body carries JSON fields; a serializer validates them before any game record is created. A successful JSON response uses HTTP 201 Created, invalid input uses 400, and unsupported methods use 405. The service layer keeps game rules away from the HTTP view. Axios sends the browser request to Django, and CORS permits the configured local frontend origin. React `useState` tracks the match, loading state and errors; `async`/`await` handles the request lifecycle. localStorage keeps the anonymous UUID across refreshes.

## Verification commands

Run from `backend`:

```powershell
python manage.py check
python manage.py test game
```

Run from `frontend`:

```powershell
npm run lint
npm run build
```

The backend test runner uses a separate test database. The database role needs permission to create that test database. Never point destructive tests at the development database.

## API endpoints

| Method | Endpoint | Status |
|---|---|---|
| GET | /api/health/ | Implemented |
| POST | /api/play/ | Implemented |
| GET | /api/history/ | Planned |
| GET | /api/statistics/ | Planned |

## Git workflow

- `main` - Stable production code
- `develop` - Development integration branch
- `feature/*` - Individual feature branch

See `.env.example` files for configuration templates. Actual credentials belong only in ignored `.env` files and should never be committed.
