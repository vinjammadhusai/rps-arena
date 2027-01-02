# RPS Arena

A full-stack Rock Paper Scissors game built using React,
Django REST Framework and PostgreSQL.

## Project Objective

Learn full-stack development, REST APIs, database management,
frontend-backend integration and professional GitHub workflows.

## Technology Stack

### Frontend
- React
- Vite
- JavaScript
- Tailwind CSS
- Axios

### Backend
- Python
- Django
- Django REST Framework
- Django CORS Headers
- Python-dotenv

### Database
- PostgreSQL
- Psycopg
- pgAdmin

### Development Tools
- Git
- GitHub
- GitHub Issues
- GitHub Projects
- Visual Studio Code

## Features

- [ ] RPS-001 - Play Game
- [ ] RPS-002 - Match History
- [ ] RPS-003 - Game Statistics
- [ ] RPS-004 - Final Testing and Deployment

## Backend Setup

Create a PostgreSQL database and database user.

```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

Configure the .env file with your database credentials
and a unique Django secret key.

```powershell
python manage.py migrate
python manage.py runserver 8001
```

## Frontend Setup

Open a separate terminal from the project root.

```powershell
cd frontend
npm ci
Copy-Item .env.example .env
npm run dev
```

## Application URLs

| Service | URL |
|---|---|
| Frontend | http://localhost:5173 |
| Backend | http://127.0.0.1:8001 |
| Health API | http://127.0.0.1:8001/api/health/ |

## API Endpoints

| Method | Endpoint | Status |
|---|---|---|
| GET | /api/health/ | Implemented |
| POST | /api/play/ | Planned |
| GET | /api/history/ | Planned |
| GET | /api/statistics/ | Planned |

## Git Branching Strategy

- main - Stable production code
- develop - Development integration branch
- feature/* - Individual feature development

## Development Workflow

1. Create GitHub issue
2. Create feature branch
3. Develop backend
4. Develop REST API
5. Integrate frontend
6. Test functionality
7. Commit and push
8. Create pull request
9. Merge into develop
10. Close GitHub issue

## Security

- Environment variables are stored in .env files.
- Actual credentials must never be committed.
- .env.example provides configuration templates.

## Project Status

RPS-000 - Initial project setup in progress.
