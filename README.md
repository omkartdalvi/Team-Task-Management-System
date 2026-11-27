# Team Task Management System

A beginner-friendly Django project for creating, assigning, prioritizing, and tracking team tasks.

## Features
- Dashboard summary: total, pending, in-progress, completed tasks
- Create, edit, delete tasks
- Assign tasks to a team member by name
- Task due dates and priority (Low/Medium/High)
- Status tracking and quick Complete/Reopen action
- Search by task title or assignee; filter by status
- Django admin panel
- SQLite database (created locally)

## Tech stack
Python, Django, HTML, CSS, JavaScript, SQLite.

## Setup (Windows)
1. Install Python 3.10+ and ensure it is added to PATH.
2. Extract this ZIP and open a terminal in the project folder.
3. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Create database tables:
   ```bash
   python manage.py migrate
   ```
6. Start server:
   ```bash
   python manage.py runserver
   ```
7. Open http://127.0.0.1:8000/

## Admin access
Create an admin user:
```bash
python manage.py createsuperuser
```
Then visit http://127.0.0.1:8000/admin/

## Notes
This is an educational/basic project. It does not include authentication for dashboard users, so add login permissions before using it in production. `DEBUG=True` and the development secret key are for local learning only.
