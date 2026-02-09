# Todo App - Complete Setup Guide

This guide will help you set up and run the Todo application from scratch.

## Prerequisites

Before starting, make sure you have:

1. **Node.js** (version 18 or higher)
   - Download from: https://nodejs.org/
   - Check version: `node --version`

2. **Python** (version 3.9 or higher)
   - Download from: https://www.python.org/
   - Check version: `python --version`

3. **Neon Database Account** (Free)
   - Sign up at: https://neon.tech/
   - Create a new project
   - Copy the connection string (it looks like: `postgresql://user:password@host/database`)

## Step 1: Get Your Database Connection String

1. Go to https://neon.tech/ and sign in
2. Create a new project (or use existing one)
3. Go to your project dashboard
4. Click on "Connection Details" or "Connection String"
5. Copy the connection string - it should look like:
   ```
   postgresql://username:password@ep-xxx-xxx.region.aws.neon.tech/dbname?sslmode=require
   ```
6. Keep this safe - you'll need it in Step 3

## Step 2: Generate Authentication Secret

Open your terminal and run this command:

**Windows (Command Prompt or PowerShell):**
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

**macOS/Linux:**
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(32))"
```

This will generate a random secret key. Copy it - you'll need it in Step 3.

Example output: `xK9mP2nQ5rT8wY1zA4bC6dE7fG0hJ3kL5mN8pQ1rS4tU`

## Step 3: Configure Environment Variables

### Backend Configuration

1. Open terminal and navigate to backend folder:
   ```bash
   cd backend
   ```

2. Copy the example environment file:
   ```bash
   copy .env.example .env
   ```
   (On macOS/Linux use: `cp .env.example .env`)

3. Open `backend/.env` file in a text editor

4. Replace the values:
   ```env
   # Paste your Neon connection string here
   DATABASE_URL=postgresql://your-actual-connection-string-here

   # Paste the secret you generated in Step 2
   AUTH_SECRET=your-generated-secret-key-here

   # These can stay as default
   AUTH_URL=http://localhost:8000
   ENVIRONMENT=development
   LOG_LEVEL=INFO
   CORS_ORIGINS=http://localhost:3000
   ```

5. Save the file

### Frontend Configuration

1. Navigate to frontend folder:
   ```bash
   cd ../frontend
   ```

2. Copy the example environment file:
   ```bash
   copy .env.local.example .env.local
   ```
   (On macOS/Linux use: `cp .env.local.example .env.local`)

3. Open `frontend/.env.local` file

4. The default values should work fine:
   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   NEXT_PUBLIC_AUTH_URL=http://localhost:8000
   ```

5. Save the file

## Step 4: Install Backend Dependencies

1. Navigate to backend folder:
   ```bash
   cd backend
   ```

2. Create a virtual environment:

   **Windows:**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

   **macOS/Linux:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```

   You should see `(venv)` appear in your terminal prompt.

3. Install Python packages:
   ```bash
   pip install -r requirements.txt
   ```

   This will take a few minutes. Wait for it to complete.

## Step 5: Install Frontend Dependencies

1. Open a NEW terminal window (keep the backend terminal open)

2. Navigate to frontend folder:
   ```bash
   cd frontend
   ```

3. Install Node.js packages:
   ```bash
   npm install
   ```

   This will take a few minutes. Wait for it to complete.

## Step 6: Setup Database Tables

1. Go back to your backend terminal (the one with `(venv)` active)

2. Make sure you're in the backend folder:
   ```bash
   cd backend
   ```

3. Run database migrations:
   ```bash
   alembic upgrade head
   ```

   You should see output like:
   ```
   INFO  [alembic.runtime.migration] Running upgrade -> xxx, create users table
   INFO  [alembic.runtime.migration] Running upgrade xxx -> yyy, create todos table
   ```

   This creates the `users` and `todos` tables in your Neon database.

## Step 7: Start the Application

You need TWO terminal windows running at the same time.

### Terminal 1 - Start Backend

1. Navigate to backend folder:
   ```bash
   cd backend
   ```

2. Activate virtual environment (if not already active):

   **Windows:**
   ```bash
   venv\Scripts\activate
   ```

   **macOS/Linux:**
   ```bash
   source venv/bin/activate
   ```

3. Start the backend server:
   ```bash
   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

   You should see:
   ```
   INFO:     Uvicorn running on http://0.0.0.0:8000
   INFO:     Application startup complete.
   ```

   **Keep this terminal running!**

### Terminal 2 - Start Frontend

1. Open a NEW terminal window

2. Navigate to frontend folder:
   ```bash
   cd frontend
   ```

3. Start the frontend server:
   ```bash
   npm run dev
   ```

   You should see:
   ```
   ▲ Next.js 14.x.x
   - Local:        http://localhost:3000
   ✓ Ready in 2.5s
   ```

   **Keep this terminal running too!**

## Step 8: Access the Application

Open your web browser and go to:

**Frontend:** http://localhost:3000

**Backend API Docs:** http://localhost:8000/docs

## Step 9: Test the Application

### Test 1: Create an Account

1. Go to http://localhost:3000
2. You'll be redirected to the sign-in page
3. Click "Sign up" link at the bottom
4. Enter your email and password (minimum 8 characters)
5. Click "Sign Up"
6. You should be automatically signed in and redirected to the todos page

### Test 2: Create a Todo

1. Click the "+ Add Todo" button
2. Enter a title (e.g., "Buy groceries")
3. Optionally add a description
4. Click "Add Todo"
5. Your todo should appear in the list

### Test 3: Mark Todo as Complete

1. Click the checkbox next to your todo
2. The todo should get a strikethrough and turn gray
3. Click the checkbox again to mark it incomplete

### Test 4: Edit a Todo

1. Click the "Edit" button on a todo
2. Change the title or description
3. Click "Save"
4. The changes should be reflected immediately

### Test 5: Delete a Todo

1. Click the "Delete" button on a todo
2. Confirm the deletion in the popup
3. The todo should be removed from the list

### Test 6: Sign Out and Sign In

1. Click "Sign Out" in the navigation bar
2. You'll be redirected to the sign-in page
3. Sign in again with your email and password
4. Your todos should still be there (data persists!)

## Troubleshooting

### Problem: Backend won't start

**Error: "Could not connect to database"**
- Check your `DATABASE_URL` in `backend/.env`
- Make sure your Neon database is running
- Verify the connection string is correct (no extra spaces)

**Error: "AUTH_SECRET must be at least 32 characters"**
- Generate a new secret using the command in Step 2
- Update `AUTH_SECRET` in `backend/.env`

**Error: "Port 8000 is already in use"**
- Another application is using port 8000
- Stop the other application or use a different port:
  ```bash
  uvicorn src.main:app --reload --host 0.0.0.0 --port 8001
  ```
- Update `NEXT_PUBLIC_API_URL` in `frontend/.env.local` to match

### Problem: Frontend won't start

**Error: "Port 3000 is already in use"**
- Another application is using port 3000
- Stop the other application or Next.js will offer to use port 3001
- Type 'y' to accept

**Error: "Module not found"**
- Delete `node_modules` folder and `package-lock.json`
- Run `npm install` again

### Problem: Can't sign up or sign in

**Error: "Network error" or "Failed to fetch"**
- Make sure backend is running on http://localhost:8000
- Check `NEXT_PUBLIC_API_URL` in `frontend/.env.local`
- Check browser console for errors (F12 → Console tab)

**Error: "Invalid credentials"**
- Make sure you're using the correct email and password
- Passwords are case-sensitive
- Try signing up with a new account

### Problem: Todos not loading

**Error: "Unauthorized" or "401"**
- Your session may have expired
- Sign out and sign in again
- Clear browser localStorage (F12 → Application → Local Storage → Clear)

**Error: "Todos not appearing after creation"**
- Check browser console for errors (F12 → Console tab)
- Check backend terminal for error messages
- Try refreshing the page

### Problem: Database migrations failed

**Error: "Table already exists"**
- Your database already has tables
- Option 1: Drop all tables in Neon dashboard and run migrations again
- Option 2: Run `alembic downgrade base` then `alembic upgrade head`

## Stopping the Application

To stop the application:

1. Go to the terminal running the backend
2. Press `Ctrl + C`

3. Go to the terminal running the frontend
4. Press `Ctrl + C`

## Restarting the Application

To restart later:

1. Open terminal, navigate to backend folder
2. Activate virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`
3. Run: `uvicorn src.main:app --reload --host 0.0.0.0 --port 8000`

4. Open another terminal, navigate to frontend folder
5. Run: `npm run dev`

6. Go to http://localhost:3000

## Project Structure

```
todo-app/
├── backend/                 # Python/FastAPI backend
│   ├── src/
│   │   ├── main.py         # Main application entry
│   │   ├── models/         # Database models
│   │   ├── services/       # Business logic
│   │   ├── api/            # API endpoints
│   │   └── middleware/     # Auth & error handling
│   ├── alembic/            # Database migrations
│   ├── .env                # Environment variables (YOU CREATE THIS)
│   └── requirements.txt    # Python dependencies
│
├── frontend/               # Next.js/TypeScript frontend
│   ├── src/
│   │   ├── app/           # Pages and layouts
│   │   ├── components/    # Reusable UI components
│   │   └── lib/           # API client and utilities
│   ├── .env.local         # Environment variables (YOU CREATE THIS)
│   └── package.json       # Node.js dependencies
│
└── SETUP_GUIDE.md         # This file
```

## API Endpoints

### Authentication (Public)
- `POST /auth/signup` - Create new account
- `POST /auth/signin` - Sign in
- `POST /auth/signout` - Sign out

### Todos (Protected - requires authentication)
- `GET /todos` - Get all your todos
- `POST /todos` - Create a new todo
- `GET /todos/:id` - Get a specific todo
- `PUT /todos/:id` - Update a todo
- `DELETE /todos/:id` - Delete a todo
- `PATCH /todos/:id/complete` - Mark todo as complete
- `PATCH /todos/:id/incomplete` - Mark todo as incomplete

## Features

- User authentication (signup, signin, signout)
- Create, read, update, delete todos
- Mark todos as complete/incomplete
- Data persistence (todos saved in database)
- User isolation (you can only see your own todos)
- Responsive design (works on mobile, tablet, desktop)
- Error handling with user-friendly messages
- Loading states for better UX

## Tech Stack

**Backend:**
- Python 3.9+
- FastAPI (web framework)
- SQLModel (ORM)
- Neon PostgreSQL (database)
- Alembic (migrations)
- JWT (authentication)

**Frontend:**
- Next.js 14 (React framework)
- TypeScript
- Tailwind CSS (styling)
- Better Auth (authentication)

## Need Help?

If you're still having issues:

1. Check the backend terminal for error messages
2. Check the frontend terminal for error messages
3. Check browser console (F12 → Console tab)
4. Make sure both backend and frontend are running
5. Verify your `.env` files are configured correctly
6. Try restarting both servers

## Success!

If everything is working, you should be able to:
- ✅ Sign up and sign in
- ✅ Create todos
- ✅ Mark todos as complete/incomplete
- ✅ Edit and delete todos
- ✅ Sign out and sign back in
- ✅ See your todos persist across sessions

Congratulations! Your todo app is now running. 🎉
