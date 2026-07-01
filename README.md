# Simple crud Backend 

A simple REST API built with **Django + Django REST Framwork** that has user
authentcation (JWT), role based access (user and admin) and crud APIs for a
Tasks. A very basic frontend (plain HTML,CSS,JS) is included to test
the APIs.

## Tech Stack

- Backend: Django, Django REST Framework
- Auth: JWT by using `djangorestframework-simplejwt`
- Database: SQLite . Can be switched to PostgreSQL/MySQL.
- Frontend: HTML, CSS, JS

## Project Structure

```
backend/
  backend_project/   -> main file
  accounts/      -> register, login, user model
  tasks/           -> crud apis for tasks
  manage.py
  requirements.txt

frontend/
  login.html
  register.html
  dashboard.html
  config.js
  style.css
```

## How to run the backend using Docker -- optional

If you have Docker installed, you can skip the manual setup and just do:

```
cd backend
docker build -t backend-app .
docker run -p 8000:8000 backend-app
```

This will install all dependencies, run migrations, and start the server
inside a container. The API will be available at `http://127.0.0.1:8000/`
same as before.

Note: since this uses SQLite, the database will reset every time the
container is removeed.
For a real deployment, use PostgreSQL and mount a volume, or connect to
an external managed database.

## How to Run the Backend == manual setup

1. Go to the backend folder
   ```
   cd backend
   ```

2. Create a virtual environment (optional but recommended)
   ```
   python -m venv venv
   source venv/bin/activate   (for mac or linux)
   venv\Scripts\activate       (for windows)
   ```

3. Install dependencies
   ```
   pip install -r requirements.txt
   ```

4. Run migrations
   ```
   python manage.py makemigrations
   python manage.py migrate
   ```

5. Run the server
   ```
   python manage.py runserver
   ```

The API will be running at `http://127.0.0.1:8000/`

## How to Run the Frontend

The frontend is plain HTML , no build step needed.


   run a simple server:
   ```
   cd frontend
   python -m http.server 5500
   ```
   then visit `http://127.0.0.1:5500/login.html`

Make sure the backend is running on `http://127.0.0.1:8000` (this is already
set in `frontend/config.js`).

## How to Use

1. Open `register.html` and create an account (choose role: user or admin)
2. Login from `login.html`
3. You will be redirected to `dashboard.html` where you can:
   - Add a new task
   - View your tasks (admin can view all tasks from all users)
   - Mark a task as completed
   - Delete a task

## Database Schema

**User**
| Field | Type |
|---|---|
| id | integer |
| username | string |
| email | string (unique) |
| password | hashed string |
| role | string (user/admin) |

**Task**
| Field | Type |
|---|---|
| id | integer |
| title | string |
| description | text |
| status | string (pending/completed) |
| owner | foreign key -> User |
| created_at | datetime |
| updated_at | datetime |

## Notes

- Passwords are hashed automatically by Django's `create_user()` method
  (Django uses PBKDF2 hashing by default).
- JWT access token is valid for 1 hour, refresh token for 1 day.
- Normal users can only see/edit/delete their own tasks.
  Admin users can see/edit/delete all tasks.
- See `api_documentation.md` for the full list of API endpoints.
- See `Scalability.md` for scalability notes.
