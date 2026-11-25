# CloudTask API

A simple REST API for task management, built with Python,
FastAPI, SQLite and Docker.

## Features

- Create tasks
- Get all tasks
- Update tasks
- Delete tasks
- Input validation with Pydantic
- SQLite database integration
- Automated API testing
- Docker containerization
- Interactive API documentation

## Tech Stack

- Python 3.14
- FastAPI
- Uvicorn
- SQLite
- Pydantic
- Pytest
- HTTPX
- Docker
- Git and GitHub

## Project Structure

```text
cloudtask-api/
├── main.py
├── bd.py
├── test_main.py
├── requirements.txt
├── Dockerfile
├── docker-result.txt
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /tasks | Get all tasks |
| POST | /tasks | Create a task |
| PUT | /tasks/{task_id} | Update a task |
| DELETE | /tasks/{task_id} | Delete a task |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/khalil-hamrouni/cloudtask-api.git
cd cloudtask-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Initialize the database

```bash
python bd.py
```

### 6. Start the API

```bash
python -m uvicorn main:app --reload
```

## API Documentation

After starting the API, open:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Tasks: http://localhost:8000/tasks

## Example Request

POST /tasks

```json
{
  "title": "Learn Docker",
  "done": false
}
```

Example response:

```json
{
  "id": 1,
  "title": "Learn Docker",
  "done": false
}
```

## Validation Rules

- The title is required.
- The title must contain at least 3 characters.
- Whitespace-only titles are not accepted.
- The done field is a boolean.
- The default value of done is false.

## Testing

Run the automated tests:

```bash
python -m pytest -v
```

Last verified result:

```text
5 passed
```

## Run with Docker

Docker allows the application to run in an isolated
environment with Python and all required dependencies.

### Prerequisites

- Docker installed
- Docker Engine running

Python does not need to be installed separately
on the host when using Docker.

### 1. Build the Docker image

```bash
docker build -t cloudtask-api:1.0 .
```

### 2. Run the container

```bash
docker run --name cloudtask-api -p 127.0.0.1:8000:8000 cloudtask-api:1.0
```

This command creates and starts a new container.

### 3. Access the API

- Swagger UI: http://localhost:8000/docs
- Tasks: http://localhost:8000/tasks

### 4. View running containers

```bash
docker ps
```

### 5. View application logs

```bash
docker logs cloudtask-api
```

### 6. Stop the container

Run this command in another terminal:

```bash
docker stop cloudtask-api
```

### 7. Start an existing container

```bash
docker start cloudtask-api
```

Use docker start instead of docker run when a container
with the same name already exists.

## Database

The application uses SQLite.

The database is initialized automatically when
the Docker container starts.

The local database and the container database
are independent.

Data is preserved when the same container is
stopped and started again.

Data is lost when the container is removed because
persistent storage is not configured yet.

## Docker Verification

The following operations were successfully tested:

- Docker image build
- Container startup
- Automatic database initialization
- Swagger UI access
- GET /tasks
- POST /tasks
- Container stop and start
- Data persistence after restart

Docker execution logs are available in
[docker-result.txt](docker-result.txt).

## Project Status

Status: In Development

### Completed

- Git and GitHub setup
- REST API development
- CRUD operations
- SQLite integration
- Input validation
- Automated API testing
- Project documentation
- Docker image build
- Docker containerization
- Docker execution verification

### Planned

- Persistent database storage with Docker volumes

## Author

Mohamed Khalil Hamrouni

GitHub: https://github.com/khalil-hamrouni