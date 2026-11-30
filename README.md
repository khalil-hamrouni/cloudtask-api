# CloudTask API

A REST API for task management built with Python, FastAPI, SQLite, Docker and Docker Compose.

The project demonstrates backend development, automated testing, containerization and persistent database storage.

## Features

- Task management with CRUD operations.
- RESTful API architecture.
- Input validation with Pydantic.
- SQLite database integration.
- Automated API testing with pytest.
- Docker containerization.
- Docker Compose service management.
- Persistent database storage with Docker volumes.
- Environment-based database configuration.
- Interactive API documentation.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Programming language |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| SQLite | Database |
| Pydantic | Input validation |
| Pytest | Automated testing |
| HTTPX | HTTP testing |
| Docker | Containerization |
| Docker Compose | Service management |
| Git & GitHub | Version control |

## Project Structure

```text
cloudtask-api/
├── main.py
├── bd.py
├── test_main.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /tasks | Get all tasks |
| POST | /tasks | Create a task |
| PUT | /tasks/{task_id} | Update a task |
| DELETE | /tasks/{task_id} | Delete a task |

## Quick Start — Docker Compose

### Prerequisites

- Git
- Docker
- Docker Compose
- Running Docker Engine

Python is not required on the host when using Docker.

### 1. Clone the repository

```bash
git clone https://github.com/khalil-hamrouni/cloudtask-api.git
cd cloudtask-api
```

### 2. Build and start the application

```bash
docker compose up --build -d
```

Docker Compose builds the application image, creates the required container, configures networking and attaches persistent storage.

The database is initialized automatically at startup.

### 3. Access the API

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Tasks: http://localhost:8000/tasks

## Docker Architecture

```text
Docker Compose
    |
    +-- API Service
    |     |
    |     +-- Docker Image
    |     +-- API Container
    |           |
    |           +-- /data/tasks.db
    |                    |
    +-- Named Volume: task_data
```

The API is accessible through port 8000 on the local machine. The SQLite database is stored in a named Docker volume independently of the container lifecycle.

## Configuration

| Setting | Value |
|---|---|
| Service name | api |
| Host address | 127.0.0.1 |
| Host port | 8000 |
| Container port | 8000 |
| Environment variable | DB_PATH |
| Database path in Compose | /data/tasks.db |
| Volume | task_data |
| Volume mount | /data |

The `DB_PATH` environment variable allows the application to use different database locations without modifying the source code.

When this variable is not defined, the application uses `tasks.db` in the directory containing `bd.py`.

## Docker Compose Commands

| Command | Purpose |
|---|---|
| `docker compose config` | Validate the Compose configuration |
| `docker compose up -d` | Start the application |
| `docker compose up --build -d` | Build and start the application |
| `docker compose ps` | List service containers |
| `docker compose logs api` | View application logs |
| `docker compose stop` | Stop containers |
| `docker compose start` | Start existing containers |
| `docker compose down` | Remove containers and the default network |
| `docker volume ls` | List Docker volumes |

## Persistent Database Storage

The application uses a named Docker volume to preserve SQLite data.

Data remains available when containers are stopped, restarted, removed or recreated through the standard Compose lifecycle.

To recreate the application while preserving its data:

```bash
docker compose down
docker compose up -d
```

**Warning:** The `docker compose down -v` command also removes the project's named volume and can delete the stored database.

## Persistence Verification

Database persistence was tested by removing and recreating the API container.

| Verification | Result |
|---|---|
| Create and retrieve a task | Passed |
| Remove the API container | Passed |
| Preserve the named volume | Passed |
| Recreate the API container | Passed |
| Confirm a different container ID | Passed |
| Retrieve the original task | Passed |
| Verify the read/write volume mount | Passed |

The same task was successfully retrieved before and after container recreation:

```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Learn Docker Compose",
      "done": false
    }
  ]
}
```

This confirms that the database content survives container recreation.

## Local Development

### 1. Create a virtual environment

```bash
python -m venv .venv
```

### 2. Activate the virtual environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Initialize the database

```bash
python bd.py
```

### 5. Start the API

```bash
python -m uvicorn main:app --reload
```

Stop the Docker Compose application first if it is already using port 8000.

## Example Request

**POST /tasks**

```json
{
  "title": "Learn Docker Compose",
  "done": false
}
```

Example response:

```json
{
  "id": 1,
  "title": "Learn Docker Compose",
  "done": false
}
```

## Validation Rules

- The title is required.
- The title must contain at least three characters after trimming whitespace.
- Whitespace-only titles are rejected.
- The done field is a boolean.
- The default value of done is false.

## Testing

Install the project dependencies and run:

```bash
python -m pytest -v
```

Last verified automated test result:

```text
5 passed in 1.10s
```

The tests cover task creation, task retrieval and input validation.

## Alternative — Standalone Docker

The application can also run without Docker Compose.

```bash
docker build -t cloudtask-api:1.0 .
docker run --name cloudtask-api -p 127.0.0.1:8000:8000 cloudtask-api:1.0
```

Stop the Compose application before using this alternative to avoid port conflicts.

To manage the standalone container:

```bash
docker logs cloudtask-api
docker stop cloudtask-api
docker start cloudtask-api
```

Unlike the Docker Compose configuration, this standalone command does not attach persistent storage. Removing the standalone container can therefore delete its database.

## Project Status

**Status: In Development**

### Completed

- [x] Git and GitHub setup
- [x] REST API development
- [x] CRUD operations
- [x] SQLite integration
- [x] Input validation
- [x] Automated API testing
- [x] Project documentation
- [x] Docker containerization
- [x] Docker Compose configuration
- [x] Environment-based database configuration
- [x] Persistent database storage
- [x] Container recreation and persistence verification

### Planned

- [ ] Continuous Integration with GitHub Actions

## Author

Mohamed Khalil Hamrouni

GitHub: https://github.com/khalil-hamrouni