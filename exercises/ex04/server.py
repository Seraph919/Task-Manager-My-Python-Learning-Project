from fastapi import FastAPI, HTTPException
from pydantic_settings import BaseSettings 
from pydantic import Field
import sqlite3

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
