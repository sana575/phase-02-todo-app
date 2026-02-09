# Implementation Plan: Phase II Full-Stack Web Application

**Branch**: `001-phase-ii-web-app` | **Date**: 2026-02-07 | **Spec**: [spec.md](./spec.md)
**Input**: Feature specification from `specs/001-phase-ii-web-app/spec.md`

## Summary

Phase II transforms the Evolution of Todo from a console application to a production-ready full-stack web application. The implementation provides authenticated user accounts with Better Auth, persistent data storage in Neon Serverless PostgreSQL, a Python REST API backend, and a Next.js frontend. Users can sign up, sign in, and manage their personal todo lists with full CRUD operations and completion status tracking. All data is isolated per user with proper authorization checks.

## Technical Context

**Language/Version**: Python 3.11+ (backend), TypeScript (frontend via Next.js)
**Primary Dependencies**: FastAPI (backend REST API), Next.js 14+ (frontend), Better Auth (authentication), SQLModel (ORM), Neon PostgreSQL (database)
**Storage**: Neon Serverless PostgreSQL with connection pooling
**Testing**: pytest (backend unit/integration), Jest or Vitest (frontend unit/integration)
**Target Platform**: Web application (Linux/macOS server for backend, modern browsers for frontend)
**Project Type**: Web application with backend/frontend separation
**Performance Goals**: Signup <1 minute, signin <30 seconds, todo creation <3 seconds, 95% action success rate
**Constraints**: No AI frameworks, no agent frameworks, no background workers, no container orchestration, no event streaming (Phase II restrictions)
**Scale/Scope**: Single-user todo management with authentication, 3 prioritized user stories (P1: Auth, P2: CRUD, P3: Status), 31 functional requirements

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

**Phase II Technology Matrix Compliance:**

✅ **Allowed Technologies (All Used):**
- Backend: Python with REST API framework (FastAPI) - ✓ Used
- Database: Neon Serverless PostgreSQL - ✓ Used
- ORM/Data Layer: SQLModel - ✓ Used
- Frontend: Next.js (React with TypeScript) - ✓ Used
- Authentication: Better Auth - ✓ Used
- Testing: pytest (backend), Jest/Vitest (frontend) - ✓ Used
- Architecture: Full-stack web application with client-server separation - ✓ Used

✅ **Prohibited Technologies (None Used):**
- No AI frameworks - ✓ Compliant
- No agent frameworks - ✓ Compliant
- No advanced orchestration - ✓ Compliant

✅ **Quality Principles Compliance:**
- Clean Architecture: Backend separates models, services, API routes; frontend separates components, pages, services
- Stateless Services: REST API is stateless; session managed via Better Auth tokens
- Single Responsibility: Each module has one clear purpose (auth, todos, validation)
- Cloud-Native Readiness: Designed for containerized deployment (Phase IV preparation)
- Security by Default: Authentication required for all todo operations, authorization checks per user

**Result**: ✅ PASS - All technologies are Phase II compliant, no violations

## Project Structure

### Documentation (this feature)

```text
specs/001-phase-ii-web-app/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
│   └── api-spec.yaml    # OpenAPI specification for REST endpoints
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/          # SQLModel data models (User, Todo)
│   ├── services/        # Business logic (auth_service, todo_service)
│   ├── api/             # FastAPI routes and controllers
│   │   ├── auth.py      # Authentication endpoints
│   │   └── todos.py     # Todo CRUD endpoints
│   ├── middleware/      # Auth middleware, error handlers
│   ├── config.py        # Configuration (database URL, Better Auth settings)
│   └── main.py          # FastAPI application entry point
├── tests/
│   ├── contract/        # API contract tests (OpenAPI compliance)
│   ├── integration/     # End-to-end API tests with test database
│   └── unit/            # Unit tests for services and models
├── alembic/             # Database migrations
├── requirements.txt     # Python dependencies
└── pytest.ini           # pytest configuration

frontend/
├── src/
│   ├── app/             # Next.js App Router pages
│   │   ├── (auth)/      # Auth route group
│   │   │   ├── signup/  # Signup page
│   │   │   └── signin/  # Signin page
│   │   ├── (protected)/ # Protected route group (requires auth)
│   │   │   └── todos/   # Todo list page
│   │   └── layout.tsx   # Root layout with auth provider
│   ├── components/      # Reusable UI components
│   │   ├── TodoList.tsx
│   │   ├── TodoItem.tsx
│   │   ├── TodoForm.tsx
│   │   └── AuthForm.tsx
│   ├── lib/             # Utilities and API client
│   │   ├── api.ts       # REST API client functions
│   │   └── auth.ts      # Better Auth client configuration
│   └── types/           # TypeScript type definitions
│       └── todo.ts
├── tests/
│   ├── integration/     # Component integration tests
│   └── unit/            # Component unit tests
├── package.json         # Node dependencies
└── next.config.js       # Next.js configuration

.env.example             # Environment variable template
README.md                # Project setup and usage instructions
```

**Structure Decision**: Web application structure (Option 2) selected because the feature requires both a backend REST API and a frontend web application. The backend/ directory contains the Python FastAPI server with database models and business logic. The frontend/ directory contains the Next.js application with React components and pages. This separation enables independent development, testing, and deployment of frontend and backend while maintaining clear boundaries between client and server concerns.

## Complexity Tracking

> **No violations - this section is empty**

All architectural decisions comply with Phase II constitutional requirements. No complexity violations to justify.

---

## Phase 0: Research & Technology Decisions

**Status**: ✅ Complete (no research needed - all technologies specified by constitution)

All technology choices are mandated by the Phase II Technology Matrix in the constitution:
- Backend framework: FastAPI (Python REST API framework)
- Database: Neon Serverless PostgreSQL
- ORM: SQLModel
- Frontend: Next.js with TypeScript
- Authentication: Better Auth

No research phase required - proceeding directly to Phase 1 design.

---

## Phase 1: Design Artifacts

### Backend Architecture

**Responsibility**: Provide RESTful API for authentication and todo management with data persistence

**API Routing Structure**:
```
/auth/signup    POST   - Create new user account
/auth/signin    POST   - Authenticate user and create session
/auth/signout   POST   - Terminate user session

/todos          GET    - List all todos for authenticated user
/todos          POST   - Create new todo for authenticated user
/todos/:id      GET    - Get specific todo (ownership check)
/todos/:id      PUT    - Update todo (ownership check)
/todos/:id      DELETE - Delete todo (ownership check)
/todos/:id/complete   PATCH - Mark todo complete (ownership check)
/todos/:id/incomplete PATCH - Mark todo incomplete (ownership check)
```

**Controller Structure**:
- `auth.py`: Handles signup, signin, signout via Better Auth integration
- `todos.py`: Handles all todo CRUD operations with user ownership validation

**Authentication Integration**:
- Better Auth manages user sessions and token generation
- Middleware extracts authenticated user from request context
- All `/todos/*` endpoints require valid authentication
- User ID from auth context used to filter and authorize todo operations

**Data Persistence Strategy**:
- SQLModel ORM for type-safe database operations
- Neon PostgreSQL connection via connection string in environment variables
- Alembic for database schema migrations
- Connection pooling for performance

**User-Todo Ownership Handling**:
- Every todo has a `user_id` foreign key referencing the users table
- All todo queries filter by `user_id = current_user.id`
- Authorization checks before update/delete operations
- Return 403 Forbidden if user attempts to access another user's todo

**Error Handling & Validation**:
- Pydantic models for request/response validation
- 400 Bad Request for invalid input (missing fields, invalid format)
- 401 Unauthorized for missing/invalid authentication
- 403 Forbidden for authorization failures (wrong user)
- 404 Not Found for non-existent resources
- 500 Internal Server Error for database/server failures
- Structured error responses with error codes and messages

### Frontend Architecture

**Next.js Application Structure**:
- App Router with route groups for auth and protected pages
- Server-side rendering for initial page loads
- Client-side navigation for subsequent interactions

**Page-Level Routing**:
```
/signin         - Sign in page (public)
/signup         - Sign up page (public)
/todos          - Todo list page (protected, requires auth)
```

**Component Responsibilities**:
- `AuthForm`: Reusable form for signup/signin with validation
- `TodoList`: Container component displaying all user's todos
- `TodoItem`: Individual todo with edit/delete/toggle actions
- `TodoForm`: Form for creating/editing todos with validation
- `Layout`: Root layout with Better Auth provider and navigation

**API Communication Strategy**:
- Centralized API client in `lib/api.ts` with typed functions
- Fetch API for HTTP requests to backend
- Authentication token automatically included in request headers
- Error handling with user-friendly messages
- Loading states during API calls

**Authentication State Handling**:
- Better Auth React hooks for auth state (`useSession`, `useUser`)
- Auth provider wraps entire application in root layout
- Protected routes check auth state and redirect to signin if unauthenticated
- Automatic token refresh handled by Better Auth
- Sign out clears session and redirects to signin page

**Responsive UI Strategy**:
- Tailwind CSS for responsive utility classes
- Mobile-first design approach
- Breakpoints: mobile (default), tablet (768px), desktop (1024px)
- Touch-friendly UI elements for mobile (larger tap targets)
- Responsive grid/flexbox layouts for todo list

### Database Design

**User Data Model**:
```
User
- id: UUID (primary key)
- email: String (unique, indexed)
- password_hash: String (hashed by Better Auth)
- created_at: DateTime
- updated_at: DateTime
```

**Todo Data Model**:
```
Todo
- id: UUID (primary key)
- user_id: UUID (foreign key -> User.id, indexed)
- title: String (required, max 200 chars)
- description: String (optional, max 1000 chars)
- is_complete: Boolean (default false)
- created_at: DateTime
- updated_at: DateTime
```

**Relationships**:
- User has many Todos (one-to-many)
- Todo belongs to one User (foreign key constraint)
- Cascade delete: When user is deleted, all their todos are deleted

**Migration Strategy**:
- Alembic for schema version control
- Initial migration creates users and todos tables
- Migration files stored in `backend/alembic/versions/`
- Run migrations on deployment before starting server
- Rollback capability for failed deployments

### Integration Architecture

**Frontend ↔ Backend Communication Flow**:
1. User interacts with frontend (e.g., clicks "Create Todo")
2. Frontend calls API client function (e.g., `createTodo(data)`)
3. API client sends HTTP request to backend with auth token
4. Backend middleware validates auth token and extracts user
5. Backend controller processes request with business logic
6. Backend service interacts with database via SQLModel
7. Backend returns JSON response with appropriate status code
8. Frontend API client handles response (success or error)
9. Frontend updates UI based on response

**Auth Token/Session Flow**:
1. User signs up or signs in via frontend form
2. Frontend sends credentials to backend `/auth/signup` or `/auth/signin`
3. Backend validates credentials with Better Auth
4. Better Auth creates session and returns token
5. Frontend stores token (Better Auth handles storage)
6. Frontend includes token in Authorization header for all subsequent requests
7. Backend middleware validates token on each request
8. Token automatically refreshed by Better Auth before expiration
9. Sign out invalidates token on backend and clears frontend storage

**Local Development Setup**:
1. Clone repository
2. Set up backend:
   - Create Python virtual environment
   - Install dependencies: `pip install -r backend/requirements.txt`
   - Configure `.env` with Neon database URL and Better Auth secrets
   - Run migrations: `alembic upgrade head`
   - Start server: `uvicorn src.main:app --reload`
3. Set up frontend:
   - Install dependencies: `npm install` in frontend/
   - Configure `.env.local` with backend API URL
   - Start dev server: `npm run dev`
4. Access application at `http://localhost:3000`
5. Backend API available at `http://localhost:8000`

---

## Next Steps

This plan is complete and ready for task generation via `/sp.tasks`.

**Phase 1 Artifacts to Generate**:
1. `data-model.md` - Detailed entity definitions with validation rules
2. `contracts/api-spec.yaml` - OpenAPI specification for all endpoints
3. `quickstart.md` - Step-by-step setup and usage guide

**After Phase 1 Completion**:
- Run `/sp.tasks` to generate atomic, testable implementation tasks
- Tasks will be organized by user story (P1: Auth, P2: CRUD, P3: Status)
- Each task will reference specific files and include acceptance criteria
