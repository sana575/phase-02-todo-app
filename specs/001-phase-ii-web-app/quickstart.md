# Quickstart Guide: Phase II Full-Stack Web Application

**Feature**: Phase II Full-Stack Web Application
**Date**: 2026-02-07
**Audience**: Developers setting up and running the application locally

## Overview

This guide provides step-by-step instructions to set up, run, and test the Phase II full-stack todo application. The application consists of a Python FastAPI backend with Neon PostgreSQL database and a Next.js frontend with Better Auth authentication.

## Prerequisites

Before starting, ensure you have the following installed:

- **Python 3.11+** - Backend runtime
- **Node.js 18+** - Frontend runtime
- **npm or yarn** - Node package manager
- **Git** - Version control
- **Neon PostgreSQL account** - Database hosting (sign up at https://neon.tech)

## Initial Setup

### 1. Clone the Repository

```bash
git clone <repository-url>
cd todo-app
git checkout 001-phase-ii-web-app
```

### 2. Set Up Environment Variables

Create environment files for both backend and frontend:

**Backend** (`backend/.env`):
```bash
# Database
DATABASE_URL=postgresql://user:password@host/database?sslmode=require

# Better Auth
AUTH_SECRET=your-secret-key-here-min-32-chars
AUTH_URL=http://localhost:8000

# Application
ENVIRONMENT=development
LOG_LEVEL=INFO
```

**Frontend** (`frontend/.env.local`):
```bash
# Backend API
NEXT_PUBLIC_API_URL=http://localhost:8000

# Better Auth
NEXT_PUBLIC_AUTH_URL=http://localhost:8000
```

**Getting Neon Database URL**:
1. Sign up at https://neon.tech
2. Create a new project
3. Copy the connection string from the dashboard
4. Paste it as `DATABASE_URL` in `backend/.env`

**Generating AUTH_SECRET**:
```bash
# Generate a secure random secret (32+ characters)
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 3. Set Up Backend

```bash
# Navigate to backend directory
cd backend

# Create Python virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run database migrations
alembic upgrade head

# Verify setup
python -c "from src.config import settings; print('Backend configured successfully')"
```

### 4. Set Up Frontend

```bash
# Navigate to frontend directory (from repo root)
cd frontend

# Install dependencies
npm install

# Verify setup
npm run build
```

## Running the Application

### Start Backend Server

```bash
# From backend/ directory with venv activated
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

**Expected output**:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**Verify backend is running**:
- Open browser to http://localhost:8000/docs
- You should see the FastAPI Swagger UI with API documentation

### Start Frontend Server

```bash
# From frontend/ directory (in a new terminal)
npm run dev
```

**Expected output**:
```
  ▲ Next.js 14.x.x
  - Local:        http://localhost:3000
  - Ready in 2.3s
```

**Verify frontend is running**:
- Open browser to http://localhost:3000
- You should see the signin page

## Using the Application

### 1. Create an Account

1. Navigate to http://localhost:3000
2. Click "Sign Up" link
3. Enter email and password
4. Click "Sign Up" button
5. You'll be automatically signed in and redirected to the todo list page

### 2. Manage Todos

**Create a Todo**:
1. On the todo list page, click "Add Todo" button
2. Enter a title (required)
3. Optionally enter a description
4. Click "Create" button
5. Todo appears in the list immediately

**Edit a Todo**:
1. Click "Edit" button on a todo
2. Modify the title or description
3. Click "Save" button
4. Changes are reflected immediately

**Delete a Todo**:
1. Click "Delete" button on a todo
2. Confirm deletion (if prompted)
3. Todo is removed from the list

**Toggle Completion Status**:
1. Click the checkbox or "Complete" button on an incomplete todo
2. Todo is marked as complete with visual distinction
3. Click again to mark as incomplete

### 3. Sign Out

1. Click "Sign Out" button in the navigation
2. You'll be redirected to the signin page
3. Your session is terminated

### 4. Sign In Again

1. Navigate to http://localhost:3000
2. Enter your email and password
3. Click "Sign In" button
4. You'll see your todos persisted from before

## Testing the Application

### Backend Tests

```bash
# From backend/ directory with venv activated

# Run all tests
pytest

# Run with coverage
pytest --cov=src --cov-report=html

# Run specific test types
pytest tests/unit/          # Unit tests only
pytest tests/integration/   # Integration tests only
pytest tests/contract/      # Contract tests only

# Run with verbose output
pytest -v
```

### Frontend Tests

```bash
# From frontend/ directory

# Run all tests
npm test

# Run with coverage
npm test -- --coverage

# Run in watch mode (for development)
npm test -- --watch

# Run specific test file
npm test -- TodoList.test.tsx
```

### Manual API Testing

**Using curl**:

```bash
# Sign up
curl -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"SecurePass123!"}'

# Sign in (save the token from response)
curl -X POST http://localhost:8000/auth/signin \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"SecurePass123!"}'

# Create todo (replace TOKEN with actual token)
curl -X POST http://localhost:8000/todos \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN" \
  -d '{"title":"Test todo","description":"Testing API"}'

# List todos
curl -X GET http://localhost:8000/todos \
  -H "Authorization: Bearer TOKEN"
```

**Using Swagger UI**:
1. Navigate to http://localhost:8000/docs
2. Click "Authorize" button
3. Enter your token (from signin response)
4. Try out the endpoints interactively

## Troubleshooting

### Backend Issues

**Database connection fails**:
- Verify `DATABASE_URL` in `backend/.env` is correct
- Check Neon dashboard to ensure database is active
- Ensure SSL mode is included: `?sslmode=require`

**Import errors**:
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements.txt`
- Check Python version: `python --version` (should be 3.11+)

**Migration errors**:
- Reset database: `alembic downgrade base && alembic upgrade head`
- Check Alembic configuration in `alembic.ini`

### Frontend Issues

**API connection fails**:
- Verify backend is running on http://localhost:8000
- Check `NEXT_PUBLIC_API_URL` in `frontend/.env.local`
- Check browser console for CORS errors

**Authentication not working**:
- Verify `AUTH_SECRET` matches between backend and frontend configs
- Clear browser cookies and local storage
- Check Better Auth configuration in both backend and frontend

**Build errors**:
- Delete `node_modules` and `.next` directories
- Reinstall: `npm install`
- Check Node version: `node --version` (should be 18+)

### Common Issues

**Port already in use**:
- Backend: Change port in uvicorn command: `--port 8001`
- Frontend: Set PORT environment variable: `PORT=3001 npm run dev`

**CORS errors**:
- Ensure backend CORS middleware allows `http://localhost:3000`
- Check browser console for specific CORS error messages

**Session expires immediately**:
- Verify `AUTH_SECRET` is at least 32 characters
- Check system clock is synchronized

## Development Workflow

### Making Changes

1. **Backend changes**:
   - Edit files in `backend/src/`
   - Server auto-reloads with `--reload` flag
   - Run tests: `pytest`
   - Check types: `mypy src/`

2. **Frontend changes**:
   - Edit files in `frontend/src/`
   - Browser auto-refreshes with Fast Refresh
   - Run tests: `npm test`
   - Check types: `npm run type-check`

3. **Database schema changes**:
   - Edit models in `backend/src/models/`
   - Create migration: `alembic revision --autogenerate -m "description"`
   - Review generated migration in `backend/alembic/versions/`
   - Apply migration: `alembic upgrade head`

### Code Quality

```bash
# Backend
cd backend
black src/              # Format code
flake8 src/             # Lint code
mypy src/               # Type check
pytest                  # Run tests

# Frontend
cd frontend
npm run lint            # Lint code
npm run format          # Format code
npm run type-check      # Type check
npm test                # Run tests
```

## Next Steps

After successfully running the application:

1. **Explore the codebase**:
   - Backend: `backend/src/` for API implementation
   - Frontend: `frontend/src/` for UI components
   - Database: `backend/alembic/versions/` for migrations

2. **Review documentation**:
   - [spec.md](./spec.md) - Feature requirements
   - [plan.md](./plan.md) - Implementation architecture
   - [data-model.md](./data-model.md) - Database schema
   - [contracts/api-spec.yaml](./contracts/api-spec.yaml) - API specification

3. **Start implementation**:
   - Run `/sp.tasks` to generate implementation tasks
   - Follow task order (P1: Auth → P2: CRUD → P3: Status)
   - Test each user story independently

## Support

For issues or questions:
- Check [plan.md](./plan.md) for architecture details
- Review [spec.md](./spec.md) for requirements
- Consult API documentation at http://localhost:8000/docs
- Check error logs in terminal output
