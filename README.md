# Task Manager — My Python Learning Project

A full-stack task manager I built to learn the modern Python web stack end to end. It takes the classic **FastAPI + SQLAlchemy + SQLite** backend, wires it to server-rendered HTML with **Jinja2**, and styles it with **Tailwind CSS**. Every layer is deliberate: there are no frameworks doing the work for me here, just the tools and patterns I wanted to understand firsthand.

> This is my learning project, not a framework. It's deliberately hand-rolled at every layer so I could build it from first principles.

## What I learned and used

| Layer | Tool | What I did with it |
|-------|------|--------------------|
| **Language** | Python | Core logic: routing, form handling, sessions, password hashing |
| **Web framework** | [FastAPI](https://fastapi.tiangolo.com/) | HTTP routes, form parsing, `RedirectResponse`, middleware |
| **Database** | SQLite + SQLAlchemy Core | Tables, queries, joins, migrations, CRUD |
| **Templating** | Jinja2 | Server-rendered pages, loops, conditionals, form reuse |
| **Styling** | Tailwind CSS | Utility classes, compiled stylesheet, responsive layout |

## Features

- **Accounts** — register, log in, log out, protected routes
- **Password security** — PBKDF2-SHA256 salted password hashing
- **Sessions** — each user sees only their own tasks, projects, and categories
- **Tasks** — create, edit, delete, and toggle complete; title, description, status, priority, category, and optional deadline
- **Dashboard** — totals for all, open, completed, and overdue tasks
- **Search & filters** — search by title/description/category, filter by status, priority, category, or project
- **Projects** — organize tasks into named projects
- **Auto-migration** — adds new columns to an existing database on startup

## Run locally

Create and activate a virtual environment (optional but recommended):

```bash
python -m venv .venv
source .venv/bin/activate
```

Install the Python packages:

```bash
python -m pip install -r requirements.txt
```

Start the application from this directory:

```bash
python -m uvicorn main:app --reload
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000), then **register an account** to get started.

### Seed with sample data

With the server still running, populate the database with a test user and 8 sample tasks:

```bash
python seed.py
```

It registers a throwaway user (random name like `tester_a1b2c`) and posts the tasks through the live HTTP API using the same session-cookie flow a real browser uses — useful for testing the dashboard, search, and filters without typing data by hand. See [`seed.py`](seed.py) for details.

## Styling

The compiled stylesheet is already included as `style/output.css`. To rebuild it after changing `style/input.css`, install Tailwind CSS and run:

```bash
npx @tailwindcss/cli -i ./style/input.css -o ./style/output.css --watch
```

## Project structure

```text
main.py              FastAPI routes, sessions, and password hashing
database.py          SQLAlchemy tables, queries, and migrations
seed.py              Registers a test user and posts sample tasks via the live API
templates/           Jinja2 templates (base, login, register, task form)
style/               Tailwind input and compiled CSS
assets/              Images used by the interface
database/database.db Local SQLite database (created at runtime, gitignored)
exercises/           Smaller step-by-step learning exercises (ex00–ex05)
```

## Exercises

Alongside the task manager, `exercises/` holds the bite-sized problems I worked
through on the way up — one folder per stage, each with a `task.txt` prompt and
my solution. Topics climb from environment config and Pydantic schemas, through
SQL/SQLAlchemy queries, up to FastAPI + Jinja2 dynamic rendering.

```text
exercises/ex00    Environment & config (dotenv, test_config)
exercises/ex01    Pydantic schemas
exercises/ex02    SQL / SQLAlchemy query variations
exercises/ex03    SQLAlchemy relations
exercises/ex04    FastAPI server basics
exercises/ex05    Dynamic rendering (Jinja2 + Tailwind)
```

Each `ex*/task.txt` is the original prompt; the matching `.py` files are my
attempts. Local databases and virtual environments inside `exercises/` are
gitignored, so only the source and prompts are versioned.

## A note on scope

This is a learning project built for myself. The frontend is server-rendered rather than a JavaScript SPA, the styling is hand-applied Tailwind rather than a component framework, and security uses well-understood primitives rather than a full auth library. Each choice was made because it taught me how the underlying technology actually works.
