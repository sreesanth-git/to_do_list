# TO DO LIST - Django Productivity App

A modern Django to-do application with authentication, tasks, reminders, notes, weekly calendar, profile settings, hobbies, special days, favorite people, dark mode, Pomodoro timer, and completion confetti.

## Tech Stack

- Python Django
- SQLite
- HTML templates
- CSS
- Vanilla JavaScript
- Pillow for image uploads

## Local Setup

1. Install dependencies:

```bash
pip install -r requirements.txt
```

2. Apply migrations:

```bash
python manage.py migrate
```

3. Create an admin user:

```bash
python manage.py createsuperuser
```

4. Run the development server:

```bash
python manage.py runserver
```

5. Open the app:

```text
http://127.0.0.1:8000/
```

## Main Apps

- `accounts` - signup, login, logout
- `tasks` - dashboard, task CRUD, task filters, completion, overdue highlighting
- `reminders` - manual reminders and task reminder popup support
- `calendar_app` - calendar events
- `profiles` - avatar, theme, hobbies, favorite persons, special days
- `notes` - sticky-note style notes

Uploaded files are stored in `media/`. Static assets live in `static/`.
