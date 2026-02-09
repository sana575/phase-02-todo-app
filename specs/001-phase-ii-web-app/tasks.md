---

description: "Task list for Phase II Full-Stack Web Application implementation"
---

# Tasks: Phase II Full-Stack Web Application

**Input**: Design documents from `specs/001-phase-ii-web-app/`
**Prerequisites**: plan.md (required), spec.md (required), data-model.md, contracts/api-spec.yaml, quickstart.md

**Tests**: Tests are NOT included in this task list (not requested in specification)

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Web app**: `backend/src/`, `frontend/src/`
- Paths shown below follow the web application structure from plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create backend project structure with src/, tests/, alembic/ directories
- [ ] T002 Create frontend project structure with src/app/, src/components/, src/lib/ directories
- [ ] T003 [P] Initialize Python project with requirements.txt (FastAPI, SQLModel, Alembic, Better Auth, pytest)
- [ ] T004 [P] Initialize Next.js project with package.json (Next.js 14+, TypeScript, Tailwind CSS, Better Auth client)
- [ ] T005 [P] Create backend/.env.example with DATABASE_URL, AUTH_SECRET, AUTH_URL placeholders
- [ ] T006 [P] Create frontend/.env.local.example with NEXT_PUBLIC_API_URL, NEXT_PUBLIC_AUTH_URL placeholders
- [ ] T007 [P] Configure pytest in backend/pytest.ini
- [ ] T008 [P] Configure Alembic in backend/alembic.ini and backend/alembic/env.py
- [ ] T009 Create README.md with project overview and setup instructions reference

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [ ] T010 Create backend/src/config.py with database URL, Better Auth settings, and environment configuration
- [ ] T011 Create backend/src/main.py with FastAPI application initialization and CORS middleware
- [ ] T012 [P] Implement database connection setup in backend/src/config.py using SQLModel engine with Neon PostgreSQL
- [ ] T013 [P] Create backend/src/middleware/error_handler.py with structured error responses (400, 401, 403, 404, 500)
- [ ] T014 Create backend/src/middleware/auth.py with Better Auth middleware for extracting authenticated user from request
- [ ] T015 [P] Create frontend/src/lib/api.ts with base API client configuration (fetch wrapper, base URL, error handling)
- [ ] T016 [P] Create frontend/src/lib/auth.ts with Better Auth client configuration
- [ ] T017 Create frontend/src/app/layout.tsx with root layout and Better Auth provider wrapper
- [ ] T018 [P] Configure Tailwind CSS in frontend/tailwind.config.js with responsive breakpoints (mobile, tablet, desktop)

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - User Authentication (Priority: P1) 🎯 MVP

**Goal**: Enable users to create accounts, sign in, and sign out using Better Auth

**Independent Test**: Create a new account, sign out, and sign back in. Verify authentication state persists and protected routes are inaccessible when signed out.

**Spec Reference**: spec.md User Story 1 (lines 10-24)
**Plan Reference**: plan.md Backend Architecture (lines 143-170), Frontend Architecture (lines 193-227), Database Design (lines 236-245)
**Data Model Reference**: data-model.md User entity (lines 13-43)
**Contract Reference**: contracts/api-spec.yaml /auth/* endpoints (lines 18-95)

### Implementation for User Story 1

- [ ] T019 [P] [US1] Create User model in backend/src/models/user.py with id, email, password_hash, created_at, updated_at fields
- [ ] T020 [US1] Create Alembic migration for users table in backend/alembic/versions/001_create_users.py
- [ ] T021 [US1] Run migration to create users table in Neon PostgreSQL database
- [ ] T022 [US1] Create backend/src/services/auth_service.py with signup, signin, signout business logic using Better Auth
- [ ] T023 [US1] Implement POST /auth/signup endpoint in backend/src/api/auth.py with email validation and duplicate check
- [ ] T024 [US1] Implement POST /auth/signin endpoint in backend/src/api/auth.py with credential validation
- [ ] T025 [US1] Implement POST /auth/signout endpoint in backend/src/api/auth.py with session invalidation
- [ ] T026 [US1] Register auth routes in backend/src/main.py
- [ ] T027 [P] [US1] Create frontend/src/types/user.ts with User and AuthResponse TypeScript types
- [ ] T028 [P] [US1] Create frontend/src/components/AuthForm.tsx with reusable form component for email/password input
- [ ] T029 [US1] Add signup API function to frontend/src/lib/api.ts (POST /auth/signup)
- [ ] T030 [US1] Add signin API function to frontend/src/lib/api.ts (POST /auth/signin)
- [ ] T031 [US1] Add signout API function to frontend/src/lib/api.ts (POST /auth/signout)
- [ ] T032 [US1] Create frontend/src/app/(auth)/signup/page.tsx with signup form using AuthForm component
- [ ] T033 [US1] Create frontend/src/app/(auth)/signin/page.tsx with signin form using AuthForm component
- [ ] T034 [US1] Implement auth state handling in frontend/src/app/layout.tsx using Better Auth hooks (useSession, useUser)
- [ ] T035 [US1] Create protected route middleware in frontend/src/app/(protected)/layout.tsx that redirects to signin if unauthenticated
- [ ] T036 [US1] Add signout button to frontend/src/app/layout.tsx navigation with signout handler

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can sign up, sign in, and sign out.

---

## Phase 4: User Story 2 - Todo Management (Priority: P2)

**Goal**: Enable authenticated users to create, view, edit, and delete their todos with full data persistence

**Independent Test**: Sign in, create several todos, view the list, edit a todo's details, delete a todo, sign out and sign back in to verify persistence.

**Spec Reference**: spec.md User Story 2 (lines 27-42)
**Plan Reference**: plan.md Backend Architecture (lines 143-191), Frontend Architecture (lines 193-233), Database Design (lines 247-269)
**Data Model Reference**: data-model.md Todo entity (lines 47-90)
**Contract Reference**: contracts/api-spec.yaml /todos/* endpoints (lines 97-380)

### Implementation for User Story 2

- [ ] T037 [P] [US2] Create Todo model in backend/src/models/todo.py with id, user_id, title, description, is_complete, created_at, updated_at fields
- [ ] T038 [US2] Create Alembic migration for todos table in backend/alembic/versions/002_create_todos.py with foreign key to users
- [ ] T039 [US2] Run migration to create todos table in Neon PostgreSQL database
- [ ] T040 [US2] Create backend/src/services/todo_service.py with CRUD business logic and user ownership validation
- [ ] T041 [US2] Implement POST /todos endpoint in backend/src/api/todos.py to create todo for authenticated user
- [ ] T042 [US2] Implement GET /todos endpoint in backend/src/api/todos.py to list all todos for authenticated user
- [ ] T043 [US2] Implement GET /todos/:id endpoint in backend/src/api/todos.py with ownership check
- [ ] T044 [US2] Implement PUT /todos/:id endpoint in backend/src/api/todos.py to update todo with ownership check
- [ ] T045 [US2] Implement DELETE /todos/:id endpoint in backend/src/api/todos.py with ownership check
- [ ] T046 [US2] Register todo routes in backend/src/main.py with auth middleware
- [ ] T047 [P] [US2] Create frontend/src/types/todo.ts with Todo and CreateTodoRequest TypeScript types
- [ ] T048 [US2] Add createTodo API function to frontend/src/lib/api.ts (POST /todos)
- [ ] T049 [US2] Add getTodos API function to frontend/src/lib/api.ts (GET /todos)
- [ ] T050 [US2] Add updateTodo API function to frontend/src/lib/api.ts (PUT /todos/:id)
- [ ] T051 [US2] Add deleteTodo API function to frontend/src/lib/api.ts (DELETE /todos/:id)
- [ ] T052 [P] [US2] Create frontend/src/components/TodoForm.tsx with form for creating/editing todos (title, description inputs)
- [ ] T053 [P] [US2] Create frontend/src/components/TodoItem.tsx with individual todo display and edit/delete buttons
- [ ] T054 [US2] Create frontend/src/components/TodoList.tsx with container component that fetches and displays all todos
- [ ] T055 [US2] Create frontend/src/app/(protected)/todos/page.tsx with todo list page using TodoList component
- [ ] T056 [US2] Implement create todo functionality in frontend/src/app/(protected)/todos/page.tsx with TodoForm modal/section
- [ ] T057 [US2] Implement edit todo functionality in TodoItem component with inline editing or modal
- [ ] T058 [US2] Implement delete todo functionality in TodoItem component with confirmation and optimistic UI update
- [ ] T059 [US2] Add empty state handling in TodoList component ("No todos yet. Create your first todo!")
- [ ] T060 [US2] Add loading states during API calls in TodoList and TodoForm components
- [ ] T061 [US2] Add error handling in TodoList and TodoForm components with user-friendly error messages

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently. Users can authenticate and perform full CRUD operations on their todos.

---

## Phase 5: User Story 3 - Todo Status Management (Priority: P3)

**Goal**: Enable authenticated users to mark todos as complete or incomplete with visual distinction and persistence

**Independent Test**: Sign in, create a todo, mark it complete, verify visual change, mark it incomplete, refresh page to verify persistence.

**Spec Reference**: spec.md User Story 3 (lines 45-58)
**Plan Reference**: plan.md Backend Architecture (lines 143-191), Frontend Architecture (lines 193-233)
**Data Model Reference**: data-model.md Todo entity is_complete field (line 55)
**Contract Reference**: contracts/api-spec.yaml /todos/:id/complete and /todos/:id/incomplete endpoints (lines 382-470)

### Implementation for User Story 3

- [ ] T062 [US3] Implement PATCH /todos/:id/complete endpoint in backend/src/api/todos.py to set is_complete=true with ownership check
- [ ] T063 [US3] Implement PATCH /todos/:id/incomplete endpoint in backend/src/api/todos.py to set is_complete=false with ownership check
- [ ] T064 [US3] Add completeTodo API function to frontend/src/lib/api.ts (PATCH /todos/:id/complete)
- [ ] T065 [US3] Add incompleteTodo API function to frontend/src/lib/api.ts (PATCH /todos/:id/incomplete)
- [ ] T066 [US3] Add completion status toggle UI to TodoItem component (checkbox or button)
- [ ] T067 [US3] Implement toggle completion handler in TodoItem component with optimistic UI update
- [ ] T068 [US3] Add visual distinction for completed todos in TodoItem component (strikethrough, different color, opacity)
- [ ] T069 [US3] Update TodoList component to display completion status for each todo

**Checkpoint**: All user stories should now be independently functional. Users can authenticate, manage todos, and track completion status.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories and final validation

- [ ] T070 [P] Add responsive design validation for mobile (375px), tablet (768px), and desktop (1920px) breakpoints
- [ ] T071 [P] Add form validation error messages for all forms (signup, signin, create/edit todo)
- [ ] T072 [P] Implement session expiration handling with automatic redirect to signin page
- [ ] T073 [P] Add API error handling for database connection failures with user-friendly messages
- [ ] T074 [P] Add authorization error handling (403) when user attempts to access another user's todo
- [ ] T075 Update README.md with complete setup instructions, environment variables, and usage guide
- [ ] T076 Create .env.example files with all required environment variables documented
- [ ] T077 Verify quickstart.md instructions work end-to-end (setup → run → test)
- [ ] T078 [P] Add loading spinners for all async operations (signin, create todo, update todo, delete todo)
- [ ] T079 [P] Add success notifications for user actions (todo created, todo updated, todo deleted)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion
  - User Story 1 (P1): Can start after Foundational - No dependencies on other stories
  - User Story 2 (P2): Can start after Foundational - No dependencies on other stories (independent)
  - User Story 3 (P3): Depends on User Story 2 (needs Todo model and CRUD endpoints)
- **Polish (Phase 6)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Independent of US1 for implementation, but requires auth for testing
- **User Story 3 (P3)**: Depends on User Story 2 (needs Todo model and endpoints to add status toggle)

### Within Each User Story

- Models before services (T019 → T022, T037 → T040)
- Services before endpoints (T022 → T023-T025, T040 → T041-T045)
- Backend endpoints before frontend API functions (T023-T025 → T029-T031, T041-T045 → T048-T051)
- API functions before UI components (T029-T031 → T032-T033, T048-T051 → T052-T054)
- Core implementation before integration (T032-T033 → T034-T036, T052-T054 → T055-T061)

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel (T003-T004, T005-T006, T007-T008)
- All Foundational tasks marked [P] can run in parallel within Phase 2 (T012-T013, T015-T016, T018)
- Once Foundational phase completes, User Stories 1 and 2 can start in parallel (if team capacity allows)
- Models within a story marked [P] can run in parallel (T019, T027-T028, T037, T047, T052-T053)
- Different user stories can be worked on in parallel by different team members after Foundational phase

---

## Parallel Example: User Story 1

```bash
# Launch all models and types for User Story 1 together:
Task T019: "Create User model in backend/src/models/user.py"
Task T027: "Create frontend/src/types/user.ts"
Task T028: "Create frontend/src/components/AuthForm.tsx"

# After backend endpoints are complete, launch all frontend API functions together:
Task T029: "Add signup API function to frontend/src/lib/api.ts"
Task T030: "Add signin API function to frontend/src/lib/api.ts"
Task T031: "Add signout API function to frontend/src/lib/api.ts"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup (T001-T009)
2. Complete Phase 2: Foundational (T010-T018) - CRITICAL - blocks all stories
3. Complete Phase 3: User Story 1 (T019-T036)
4. **STOP and VALIDATE**: Test User Story 1 independently
   - Create account → Sign in → Sign out → Sign in again
   - Verify protected routes redirect when not authenticated
   - Verify session persists across page refreshes
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready (T001-T018)
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!) (T019-T036)
3. Add User Story 2 → Test independently → Deploy/Demo (T037-T061)
4. Add User Story 3 → Test independently → Deploy/Demo (T062-T069)
5. Add Polish → Final validation → Deploy (T070-T079)
6. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together (T001-T018)
2. Once Foundational is done:
   - Developer A: User Story 1 (T019-T036)
   - Developer B: User Story 2 (T037-T061) - can work in parallel with US1
   - Developer C: Prepare User Story 3 (review plan, prepare environment)
3. After US2 completes:
   - Developer C: User Story 3 (T062-T069)
4. All developers: Polish phase (T070-T079)

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
- All file paths are from plan.md project structure (lines 66-114)
- All endpoints are from contracts/api-spec.yaml
- All entities are from data-model.md
- All user stories are from spec.md (lines 10-58)
