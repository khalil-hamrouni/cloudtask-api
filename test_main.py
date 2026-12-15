from fastapi.testclient import TestClient
from main import app
import main
import sqlite3
import pytest



client=TestClient(app)

@pytest.fixture
def test_bd(tmp_path,monkeypatch):
  db_path=tmp_path/"task_test.bd"
  connection=sqlite3.connect(db_path)
  connection.execute("""
    CREATE TABLE tasks (
        id INTEGER PRIMARY KEY,
        title TEXT NOT NULL,
        done INTEGER NOT NULL DEFAULT 0
            CHECK(done IN (0, 1))
    )
""")
  connection.commit()
  connection.close()
  monkeypatch.setattr(
        main,
        "get_db_connection",
        lambda: sqlite3.connect(db_path)
    )

def test_create_task_without_title():
    response=client.post(
        "/tasks",
        json={
            "done":False
        }
    )
    assert response.status_code==422

def test_get_task(test_bd):
 response=client.get("/tasks")
 assert response.status_code ==200 
 assert "tasks" in response.json()
 assert isinstance(response.json()["tasks"],list)

def test_create_task(test_bd):
   response=client.post(
       "/tasks",
        json={
          "title":"learn pytest",
           "done": False
           }
        )
   assert response.status_code in(200,201)
   data=response.json()
   assert data["title"] == "learn pytest"
   assert data["done"] is False
   assert isinstance(data["id"], int)

def test_create_task_and_get(test_bd):
    create_task=client.post(
       "/tasks",
       json={
            "title": "Read test task",
            "done": False
        }
    )
    assert create_task.status_code ==201
    id_task=create_task.json()["id"]
    response=client.get(
       "/tasks"
    )
    assert response.status_code==200
    tasks=response.json()["tasks"]
    assert any(
       task["id"]==id_task and task["title"]=="Read test task"
       for task in tasks
    )
def test_reject_whiteespace_title(test_bd):
 responce=client.post(
    "/tasks",
    json={
       "title":"   ",
       "done":False
    }
 )
 assert responce.status_code ==422

@pytest.mark.parametrize(
    "minutes, difficulty, priority, expected",
    [
        (60, 2, 3, 1),
        (100, 3, 1, 0)
    ]
)
def test_predict_valid_input(minutes, difficulty, priority, expected):
    response = client.post("/predict", json={
        "estimated_minutes": minutes,
        "difficulty": difficulty,
        "priority": priority
    })

    assert response.status_code == 200
    assert response.json()["prediction"] == expected

@pytest.mark.parametrize(
    "payload, expected_field, expected_error",
    [
        (
            {"estimated_minutes": 60, "difficulty": 2},
            "priority",
            "missing"
        ),
        (
            {"estimated_minutes": 60, "difficulty": "abc", "priority": 3},
            "difficulty",
            "int_parsing"
        ),
        (
            {"estimated_minutes": 10, "difficulty": 2, "priority": 3},
            "estimated_minutes",
            "greater_than_equal"
        ),
        (
            {"estimated_minutes": 60, "difficulty": 5, "priority": 3},
            "difficulty",
            "less_than_equal"
        )
    ]
)
def test_predict_invalid_input(payload, expected_field, expected_error):
    response = client.post("/predict", json=payload)

    assert response.status_code == 422

    error = response.json()["detail"][0]

    assert error["loc"] == ["body", expected_field]
    assert error["type"] == expected_error

def test_update_task(test_bd):
    response = client.post("/tasks", json={
        "title": "Original task",
        "done": False
    })

    assert response.status_code == 201
    task_id = response.json()["id"]

    response = client.put(f"/tasks/{task_id}", json={
        "title": "Updated task",
        "done": True
    })

    assert response.status_code == 200

    response = client.get("/tasks")
    assert response.status_code == 200

    tasks = response.json()["tasks"]

    assert any(
        task["id"] == task_id
        and task["title"] == "Updated task"
        and task["done"] is True
        for task in tasks
    )
def test_delete_task(test_bd):
    response = client.post("/tasks", json={
        "title": "Task to delete",
        "done": False
    })

    assert response.status_code == 201
    task_id = response.json()["id"]

    response = client.delete(f"/tasks/{task_id}")
    assert response.status_code == 200

    response = client.get("/tasks")
    assert response.status_code == 200

    tasks = response.json()["tasks"]

    assert not any(
        task["id"] == task_id
        for task in tasks
    )