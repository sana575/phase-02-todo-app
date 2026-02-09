# Data Model: Phase II Full-Stack Web Application

**Feature**: Phase II Full-Stack Web Application
**Date**: 2026-02-07
**Source**: Derived from [spec.md](./spec.md) and [plan.md](./plan.md)

## Overview

This document defines the data models for Phase II, including entity definitions, field specifications, validation rules, and relationships. The data layer uses SQLModel (combining SQLAlchemy and Pydantic) for type-safe database operations with Neon Serverless PostgreSQL.

## Entities

### User

**Purpose**: Represents an authenticated user account in the system. Each user can own multiple todos and can only access their own data.

**Fields**:

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | Primary Key, Auto-generated | Unique identifier for the user |
| email | String(255) | Unique, Not Null, Indexed | User's email address for authentication |
| password_hash | String(255) | Not Null | Hashed password (managed by Better Auth) |
| created_at | DateTime | Not Null, Default: now() | Timestamp when user account was created |
| updated_at | DateTime | Not Null, Default: now(), Auto-update | Timestamp when user account was last modified |

**Validation Rules**:
- Email must be valid email format (RFC 5322 compliant)
- Email must be unique across all users
- Password must meet Better Auth requirements (handled by Better Auth)
- Email is case-insensitive for uniqueness checks

**Indexes**:
- Primary index on `id`
- Unique index on `email` (case-insensitive)

**Relationships**:
- Has many `Todo` (one-to-many relationship via `user_id` foreign key)

**Business Rules**:
- Users cannot be created without a valid email and password
- Email cannot be changed after account creation (Phase II constraint)
- Deleting a user cascades to delete all their todos

---

### Todo

**Purpose**: Represents a todo item belonging to a specific user. Contains the task details and completion status.

**Fields**:

| Field | Type | Constraints | Description |
|-------|------|-------------|-------------|
| id | UUID | Primary Key, Auto-generated | Unique identifier for the todo |
| user_id | UUID | Foreign Key (User.id), Not Null, Indexed | Owner of this todo |
| title | String(200) | Not Null | Brief description of the todo task |
| description | String(1000) | Nullable | Optional detailed description |
| is_complete | Boolean | Not Null, Default: false | Completion status of the todo |
| created_at | DateTime | Not Null, Default: now() | Timestamp when todo was created |
| updated_at | DateTime | Not Null, Default: now(), Auto-update | Timestamp when todo was last modified |

**Validation Rules**:
- Title is required and cannot be empty string
- Title maximum length: 200 characters
- Description is optional
- Description maximum length: 1000 characters
- is_complete defaults to false for new todos
- user_id must reference an existing user

**Indexes**:
- Primary index on `id`
- Index on `user_id` (for efficient user-specific queries)
- Composite index on `(user_id, created_at)` for sorted listing

**Relationships**:
- Belongs to one `User` (many-to-one relationship via `user_id` foreign key)

**Business Rules**:
- Todos cannot exist without an associated user
- Users can only access, modify, or delete their own todos
- Title cannot be empty or whitespace-only
- Completion status can be toggled between true and false
- Deleting a user cascades to delete all their todos

---

## Relationships Diagram

```
User (1) ----< (many) Todo

User:
- id (PK)
- email (unique)
- password_hash
- created_at
- updated_at

Todo:
- id (PK)
- user_id (FK -> User.id)
- title
- description
- is_complete
- created_at
- updated_at
```

## Database Constraints

**Foreign Key Constraints**:
- `Todo.user_id` references `User.id`
  - ON DELETE CASCADE (deleting user deletes all their todos)
  - ON UPDATE CASCADE (updating user id updates all todo references)

**Unique Constraints**:
- `User.email` must be unique (case-insensitive)

**Check Constraints**:
- `Todo.title` length > 0 (no empty strings)
- `User.email` matches email format pattern

## Migration Strategy

**Initial Migration** (001_create_users_and_todos):
1. Create `users` table with all fields and constraints
2. Create `todos` table with all fields and constraints
3. Add foreign key constraint from `todos.user_id` to `users.id`
4. Create indexes on `users.email`, `todos.user_id`, and composite index on `(todos.user_id, todos.created_at)`

**Migration Tool**: Alembic
**Migration Location**: `backend/alembic/versions/`
**Migration Naming**: `{revision}_{description}.py`

## Data Access Patterns

**User Operations**:
- Create user: Insert into users table with hashed password
- Find user by email: Query users where email = ? (case-insensitive)
- Find user by id: Query users where id = ?
- Delete user: Delete from users where id = ? (cascades to todos)

**Todo Operations**:
- Create todo: Insert into todos table with user_id from authenticated user
- List user's todos: Query todos where user_id = ? order by created_at desc
- Get specific todo: Query todos where id = ? and user_id = ?
- Update todo: Update todos set title/description where id = ? and user_id = ?
- Delete todo: Delete from todos where id = ? and user_id = ?
- Toggle completion: Update todos set is_complete = ? where id = ? and user_id = ?

**Authorization Pattern**:
All todo operations include `user_id` filter to ensure users can only access their own data.

## State Transitions

**Todo Completion Status**:
```
[Created] -> is_complete = false
    |
    v
[Mark Complete] -> is_complete = true
    |
    v
[Mark Incomplete] -> is_complete = false
    |
    (cycle repeats)
```

**User Account Status**:
```
[Signup] -> User created with hashed password
    |
    v
[Active] -> User can sign in and manage todos
    |
    v
[Deleted] -> User and all todos removed (no soft delete in Phase II)
```

## Data Validation Summary

**At Application Layer (Pydantic/SQLModel)**:
- Email format validation
- String length validation (title, description)
- Required field validation
- Type validation (UUID, String, Boolean, DateTime)

**At Database Layer (PostgreSQL)**:
- Foreign key constraints
- Unique constraints
- Not null constraints
- Check constraints (title length > 0)

**At Business Logic Layer**:
- User ownership validation (authorization)
- Email uniqueness check before user creation
- Todo existence check before operations
- User authentication validation via Better Auth
