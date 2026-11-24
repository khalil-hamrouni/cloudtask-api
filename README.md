# CloudTask API

A REST API for task management built with Python, FastAPI,
and SQLite.

## Features

- Create, read, update, and delete tasks (CRUD).
- Persistent data storage using SQLite.
- Input validation using Pydantic.
- Error handling for invalid input and missing tasks.
- Interactive API documentation with Swagger UI.
- Automated tests using pytest.

## Technologies

- Python
- FastAPI
- SQLite
- Pydantic
- Uvicorn
- pytest
- HTTPX
- Git & GitHub

## Project Structure

```text
cloudtask-api/
├── main.py
├── bd.py
├── test_main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/khalil-hamrouni/cloudtask-api.git
cd cloudtask-api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Initialize the database:

```bash
python bd.py
```

## Run the Application

```bash
python -m uvicorn main:app --reload
```

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | /tasks | Create a task |
| GET | /tasks | Get all tasks |
| PUT | /tasks/{task_id} | Update a task |
| DELETE | /tasks/{task_id} | Delete a task |

## Example Request

POST /tasks

```json
{
  "title": "Learn FastAPI",
  "done": false
}
```

## Validation Rules

- The title is required.
- Leading and trailing whitespace is removed.
- The title must contain at least three characters.
- The default value of done is false.
- Invalid input returns HTTP 422.
- Updating or deleting an unknown task returns HTTP 404.

## Testing

Run automated tests:

```bash
python -m pytest -v test_main.py
```

Latest local test result: 5 passed.

Test coverage includes:

- Creating a task.
- Reading tasks.
- Creating and retrieving a task.
- Rejecting a missing title.
- Rejecting a whitespace-only title.

## Project Status

In development.

Completed:
- REST API endpoints
- SQLite integration
- Input validation and error handling
- Automated API tests

Planned:
- Docker containerization

## Author

Mohamed Khalil Hamrouni

GitHub: https://github.com/khalil-hamrouni