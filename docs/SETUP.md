# CivicPulse AI - Development Setup

**Version:** 1.0  
**Status:** Planned setup guide; commands become executable as the corresponding source files are created.

## 1. Purpose

This document describes the local development environment for the React + TypeScript frontend, FastAPI backend, and PostgreSQL database. It intentionally avoids pinning tool versions until compatibility is checked and versions are selected in the repository.

## 2. Prerequisites

Install and verify:

- Git
- Python 3 (select and record a supported version for the project)
- Node.js LTS and npm
- PostgreSQL
- Visual Studio Code or another editor
- Optional: Docker and Docker Compose

Check installations:

```bash
git --version
python --version
node --version
npm --version
psql --version
```

On some Linux systems, use `python3` instead of `python`.

## 3. Repository setup

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd CivicPulse-AI
```

Create and maintain `.gitignore` before adding local environments. Do not commit `.env`, virtual environments, `node_modules`, build output, or uploaded user files.

## 4. Suggested environment variables

Create `.env.example` with placeholder values only. The actual `.env` file stays local and is excluded from Git.

```dotenv
APP_ENV=development
APP_NAME=CivicPulse AI
API_V1_PREFIX=/api/v1
DATABASE_URL=postgresql+psycopg://<username>:<password>@localhost:5432/<database_name>
JWT_SECRET_KEY=replace_with_a_long_random_secret
ACCESS_TOKEN_EXPIRE_MINUTES=30
CORS_ORIGINS=http://localhost:5173
UPLOAD_DIR=./storage/uploads
```

These are proposed configuration names, not proof that application code already reads them. Keep variable names synchronized with the actual settings module. Never use the example secret in a real environment.

## 5. PostgreSQL setup

1. Install and start PostgreSQL.
2. Create a development database and a dedicated application user.
3. Grant only the permissions required by the application.
4. Keep credentials in local environment configuration.
5. Verify the connection with `psql` or the selected database client.

Do not create production credentials for local development.

## 6. Backend setup

From the repository root:

```bash
cd backend
python -m venv .venv
```

Activate the environment:

**Windows PowerShell**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux/macOS**

```bash
source .venv/bin/activate
```

After `requirements.txt` is created:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

When `app/main.py` exists and the dependencies are installed:

```bash
uvicorn app.main:app --reload
```

Expected local API base URL: `http://127.0.0.1:8000`; FastAPI interactive documentation is normally available at `/docs` during development, unless disabled by configuration.

## 7. Database migrations

After SQLAlchemy models and Alembic configuration exist:

```bash
alembic upgrade head
```

Create migrations only after reviewing model changes:

```bash
alembic revision --autogenerate -m "describe schema change"
alembic upgrade head
```

Review generated migration files before applying them. Autogeneration is not a substitute for schema review.

## 8. Frontend setup

After the React application and `package.json` exist:

```bash
cd frontend
npm install
npm run dev
```

The Vite development server commonly uses `http://localhost:5173`; confirm the actual URL printed by the command and keep CORS configuration aligned.

## 9. Running the project

During development, run PostgreSQL, FastAPI, and the React development server in separate terminals. Confirm the configured API base URL and CORS origins match the local environment.

## 10. Troubleshooting

| Problem | Checks |
|---|---|
| Python command not found | Try `python3`; verify Python installation and PATH. |
| Virtual environment activation fails | Confirm the environment exists; use the command for your shell/OS. |
| Database connection refused | Confirm PostgreSQL is running, host/port are correct, and credentials/database exist. |
| Alembic cannot find config | Run from the backend directory or pass the correct config path. |
| CORS error | Check frontend origin and backend CORS allowlist. |
| npm dependency error | Check Node version, package lock, and install output before deleting files. |
| Port already in use | Identify the process using the port or configure another local port. |

## 11. Setup completion checklist

- [ ] Git repository cloned and clean.
- [ ] Python, Node.js, npm, PostgreSQL versions recorded.
- [ ] Backend virtual environment created.
- [ ] Backend dependencies installed after requirements file exists.
- [ ] PostgreSQL development database created.
- [ ] `.env.example` committed and `.env` ignored.
- [ ] Alembic configured and first migration reviewed.
- [ ] Frontend dependencies installed after package file exists.
- [ ] Frontend and backend can run locally.
- [ ] Setup steps verified on the actual development machine.
