from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, StringConstraints ,Field
from typing import Annotated
from bd import get_db_connection
from ai.predictor import predict_completion


app=FastAPI()


class TaskCreate(BaseModel):
    title: Annotated[str,
                     StringConstraints(
                       strip_whitespace=True,
                       min_length=3
                     )
    ]
    done: bool = False

class PredictionRequest(BaseModel):
    estimated_minutes:int=Field(ge=15,le=120)
    difficulty:int=Field(ge=1,le=3)
    priority:int=Field(ge=1,le=3)

@app.post("/predict")
def predict_task(task:PredictionRequest):
  # prediction=predict_completion(
  #   task.estimated_minutes,task.difficulty,task.priority
  # )
  prediction=predict_completion(
      **task.model_dump()
    )
  return{
       "prediction":prediction
  }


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