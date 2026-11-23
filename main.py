from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
import sqlite3
from pathlib import Path
from typing import Annotated
from pydantic import StringConstraints


app=FastAPI()

def get_db_connection():
    db_path = Path(__file__).with_name("tasks.db")
    return sqlite3.connect(db_path)

class TaskCreate(BaseModel):
    title: Annotated[str,
                     StringConstraints(
                       strip_whitespace=True,
                       min_length=3
                     )
    ]
    done: bool = False

@app.post("/tasks",status_code=201)
def create_task(task : TaskCreate):
  connection = get_db_connection()
  try:
    cursor=connection.execute(
      "insert into tasks (title,done) values(?,?)",
      (task.title,int(task.done))
    )
    connection.commit()
  finally:
    connection.close()
  task_id=cursor.lastrowid
  return{
    "id":task_id,
    "title":task.title,
    "done"  : task.done
  }


@app.put("/tasks/{task_id}")
def update_task(task_id:int , task:TaskCreate):
 connection = get_db_connection()  
 try:
   cursor=connection.execute(
     """
      update tasks
      set title=?,done =?
      where id=?
    """,
  (task.title,int(task.done),task_id)
   )
   connection.commit()
   if cursor.rowcount==0:
     raise HTTPException(
       status_code=404,
       detail="task not found"
     )
 finally:
    connection.close()

 return {
   "id":task_id,
   "title":task.title,
   "done":task.done
 }

@app.get("/tasks")
def get_task():
    connection = get_db_connection()
    try:
      cursor=connection.execute(
        """
          select * from tasks
        """ 
      )
      rows=cursor.fetchall()
    finally:
      connection.close()
    tasks=[]
    for row in rows:
      task={"id":row[0],
            "title":row[1],
            "done":bool(row[2])
            }
      tasks.append(task)
    return{"tasks": tasks}

@app.delete("/tasks/{task_id}")
def delete_task(task_id:int):
 connection = get_db_connection()
 try:
    cursor=connection.execute("""
    delete from tasks where id=?     
      """,
      (task_id,)
       )
    connection.commit()
    if cursor.rowcount==0:
      raise HTTPException(
        status_code=404,
        detail="task not found"
      )
 finally:
   connection.close()
 return {
   "message":"task deleted",
   "id":task_id
 }