from fastapi import FastAPI
from pydantic import BaseModel



app=FastAPI()


class TaskCreate(BaseModel):
    title: str
    done: bool = False


@app.post("/task")
def create_task(task : TaskCreate):
  return{
    "message":"task_received",
    "task"  : task
  }

@app.get("/")
def home():
 return {"message":"hello from my first API devlopee by khalil"}

@app.get("/health")
def health():
 return{"status":"ok"}

@app.get("/task")
def get_task():
    task=[
       {"id":1,"titre":"learn python","done":True},
       {"id":2,"titre":"learn FastAPI","done":False}
    ]
    return{"task": task}