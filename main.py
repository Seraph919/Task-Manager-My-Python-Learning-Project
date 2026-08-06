import hashlib
import hmac
import os
import secrets
from datetime import date, datetime

from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.middleware.sessions import SessionMiddleware

from database import (
    add_project, add_task, add_user, delete_task, get_projects_by_user, get_task,
    get_tasks_by_user, get_user_by_email, get_user_by_id, toggle_task_done, update_task,
)

app = FastAPI()
app.add_middleware(SessionMiddleware, secret_key=os.getenv("SESSION_SECRET", "seraphime00919"))
app.mount("/style", StaticFiles(directory="style"), name="style")
app.mount("/assets", StaticFiles(directory="assets"), name="assets")
templates = Jinja2Templates(directory="templates")


def hash_password(password, salt=None):
    salt = salt or secrets.token_hex(16)
    digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt.encode(), 310_000).hex()
    return f"pbkdf2_sha256${salt}${digest}"


def password_is_valid(password, stored):
    try:
        _, salt, expected = stored.split("$", 2)
        return hmac.compare_digest(hash_password(password, salt), stored)
    except ValueError:
        return hmac.compare_digest(password, stored)


def current_user(request):
    user_id = request.session.get("user_id")
    return get_user_by_id(user_id) if user_id else None


def require_user(request):
    user = current_user(request)
    return user, None if user else RedirectResponse("/login", status_code=303)


def task_form_values(title, description, status, due_date, priority, category, project_id):
    return dict(title=title, description=description, status=status, deadline=due_date, priority=priority,
                category=category, project_id=project_id)


@app.get("/")
def root(request: Request, q: str = "", status: str = "", priority: str = "", category: str = "", project_id: int | None = None):
    user, redirect = require_user(request)
    if redirect:
        return redirect
    tasks = get_tasks_by_user(user["id"], q, status, priority, category, project_id)
    all_tasks = get_tasks_by_user(user["id"])
    today = date.today().isoformat()
    stats = {"total": len(all_tasks), "done": sum(t["status"] == "Done" for t in all_tasks),
             "open": sum(t["status"] != "Done" for t in all_tasks),
             "overdue": sum(t["status"] != "Done" and t["deadline"] and t["deadline"][:10] < today for t in all_tasks)}
    categories = sorted({t["category"] for t in all_tasks if t["category"]})

    return templates.TemplateResponse(request, "base.html", {"tasks": tasks, "stats": stats, "user": user,
        "projects": get_projects_by_user(user["id"]), "categories": categories,
        "filters": {"q": q, "status": status, "priority": priority, "category": category, "project_id": project_id}})


@app.get("/login")
def login_page(request: Request):
    return RedirectResponse("/", 303) if current_user(request) else templates.TemplateResponse(request, "login.html", {"mode": "login"})


@app.post("/login")
def login(request: Request, email: str = Form(...), password: str = Form(...)):
    user = get_user_by_email(email)
    if not user or not password_is_valid(password, user["password"]):
        return templates.TemplateResponse(request, "login.html", {"mode": "login", "error": "Invalid email or password."}, status_code=400)
    if not user["password"].startswith("pbkdf2_sha256$"):
        from database import engine, Users
        from sqlalchemy import update
        with engine.begin() as connection:
            connection.execute(update(Users).where(Users.c.id == user["id"]).values(password=hash_password(password)))
    request.session.clear()
    request.session["user_id"] = user["id"]
    return RedirectResponse("/", status_code=303)


@app.get("/register")
def register_page(request: Request):
    return templates.TemplateResponse(request, "register.html", {"mode": "register"})


@app.post("/register")
def register(request: Request, username: str = Form(...), email: str = Form(...), password: str = Form(...)):
    if get_user_by_email(email):
        return templates.TemplateResponse(request, "register.html", {"mode": "register", "error": "An account with that email already exists."}, status_code=400)
    if len(password) < 8:
        return templates.TemplateResponse(request, "register.html", {"mode": "register", "error": "Use at least 8 characters."}, status_code=400)
    user_id = add_user(username, email, hash_password(password))
    request.session.clear()
    request.session["user_id"] = user_id
    return RedirectResponse("/", status_code=303)


@app.post("/logout")
def logout(request: Request):
    request.session.clear()
    return RedirectResponse("/login", status_code=303)


@app.get("/add_task")
def add_task_page(request: Request):
    user, redirect = require_user(request)
    if redirect:
        return redirect
    return templates.TemplateResponse(request, "add_task.html", {"user": user, "projects": get_projects_by_user(user["id"]), "task": None})


@app.post("/add_task")
def adding_task(request: Request, title: str = Form(...), description: str = Form(""), status: str = Form("Not Done"), due_date: datetime | None = Form(None), priority: str = Form("medium"), category: str = Form(""), project_id: int | None = Form(None)):
    user, redirect = require_user(request)
    if redirect:
        return redirect
    add_task(user_id=user["id"], **task_form_values(title, description, status, due_date, priority, category, project_id))
    return RedirectResponse("/", status_code=303)


@app.get("/tasks/{task_id}/edit")
def edit_task_page(task_id: int, request: Request):
    user, redirect = require_user(request)
    if redirect:
        return redirect
    task = get_task(task_id, user["id"])
    return RedirectResponse("/", 303) if not task else templates.TemplateResponse(request, "add_task.html", {"user": user, "projects": get_projects_by_user(user["id"]), "task": task})


@app.post("/tasks/{task_id}/edit")
def edit_task(task_id: int, request: Request, title: str = Form(...), description: str = Form(""), status: str = Form("Not Done"), due_date: datetime | None = Form(None), priority: str = Form("medium"), category: str = Form(""), project_id: int | None = Form(None)):
    user, redirect = require_user(request)
    if redirect:
        return redirect
    update_task(task_id, user["id"], **task_form_values(title, description, status, due_date, priority, category, project_id))
    return RedirectResponse("/", status_code=303)


@app.post("/tasks/{task_id}/complete")
def complete_task(task_id: int, request: Request):
    user, redirect = require_user(request)
    if redirect:
        return redirect
    toggle_task_done(task_id, user["id"])
    return RedirectResponse("/", status_code=303)


@app.post("/tasks/{task_id}/delete")
def remove_task(task_id: int, request: Request):
    user, redirect = require_user(request)
    if redirect:
        return redirect
    delete_task(task_id, user["id"])
    return RedirectResponse("/", status_code=303)


@app.post("/projects")
def create_project(request: Request, name: str = Form(...)):
    user, redirect = require_user(request)
    if redirect:
        return redirect
    if name.strip():
        add_project(name, user["id"])
    return RedirectResponse("/add_task", status_code=303)
