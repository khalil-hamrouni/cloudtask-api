import sqlite3

connection = sqlite3.connect("tasks.db")

connection.execute(
    """
  create table if not exists tasks (
    id integer primary key,
    title text not null,
    done integer not null default 0 
    check ( done in (0,1) )
  ) 
    """
)

connection.commit()

print("task table create suuucffel")

connection.close()
