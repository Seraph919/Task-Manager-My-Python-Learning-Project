from fastapi import FastAPI, HTTPException, Request
from pydantic_settings import BaseSettings 
from pydantic import Field
import sqlite3
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")


def get_db(name):
    conn = sqlite3.connect(name)
    cursur = conn.cursor()
    return conn, cursur

def users():
    conn, cursur = get_db("local.db")
    prompt = '''SELECT * FROM users'''
    returned = conn.execute(prompt).fetchall()
    conn.close()
    return returned


number_of_users = 3
class Item(BaseSettings):
    user_id: int
    is_completed: int
    title: str

def pull_tasks():
    conn, cursor = get_db("local.db")
    prompt = '''SELECT * FROM Task'''
    Tasks = conn.execute(prompt).fetchall()
    tasks = [
    {"id": row[0], "title": row[1], "is_completed": row[2], "user_id": row[3]}
    for row in Tasks
]
    return tasks

app = FastAPI()

@app.get("/")
def root():
    return {"wach":"wach2"}

@app.get("/users")
def get_users():
    return users()

@app.post("/tasks")
def add_task(task: Item, status_code=201):
    conn, cursur = get_db("local.db")
    try:
        conn.execute("insert into Task(title, user_id, is_completed) values(?, ?, ?)", (task.title, task.user_id, task.is_completed))
        conn.commit()
        conn.close()
        return {"message": "user created"}
    except BaseException as e:
        print(e)

@app.get("/tasks")
def get_tasks(request: Request):
    tasks = pull_tasks() 
    print(tasks)
    return templates.TemplateResponse(request, "app.html", {"tasks": tasks})