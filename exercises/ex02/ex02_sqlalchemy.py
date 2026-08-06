from fastapi import FastAPI, HTTPException, Depends

app = FastAPI()



from sqlalchemy import create_engine, column, Integer, String, MetaData, Table, Column, insert
from pydantic import BaseModel
from typing import Optional, List


engine = create_engine('sqlite:///localsql.db', echo=True)
meta = MetaData()

users = Table(
  "users",
  meta,
  Column("id", Integer, primary_key=True),
  Column("username", String)
)

meta.create_all(engine)
conn = engine.connect()

insert_command = users.insert().values(username="seraph")

conn.execute(insert_command)

conn.commit()



