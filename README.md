# CloudTask API

[![CloudTask CI](https://github.com/khalil-hamrouni/cloudtask-api/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/khalil-hamrouni/cloudtask-api/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-REST_API-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)

A containerized REST API for task management with an integrated machine learning service that predicts whether a task is likely to be completed on time.

Built with FastAPI, SQLite and scikit-learn, CloudTask combines persistent storage, validated API requests, reusable model inference, automated integration tests and continuous integration.

## Highlights

- Full task CRUD operations backed by SQLite.
- Dedicated prediction endpoint with Pydantic input validation.
- Pre-trained decision tree loaded once per application process.
- 13 passing local automated tests covering CRUD and prediction requests.
- Docker Compose deployment for local development with persistent database storage.
- GitHub Actions CI and interactive OpenAPI documentation.

## Quick Start — Docker Compose

**Prerequisites:** Git, Docker Engine and Docker Compose. Repository access is required while the repository is private.

```bash
git clone https://github.com/khalil-hamrouni/cloudtask-api.git
cd cloudtask-api
docker compose up --build -d
```

The application initializes its SQLite database at startup. The trained model is included in the image; no separate training step or host Python installation is required.

Open [Swagger UI](http://127.0.0.1:8000/docs) to explore and execute requests, or [ReDoc](http://127.0.0.1:8000/redoc) for the API reference.

### Try a prediction

PowerShell:

```powershell
Invoke-RestMethod -Method Post `
  -Uri "http://127.0.0.1:8000/predict" `
  -ContentType "application/json" `
  -Body '{"estimated_minutes":60,"difficulty":2,"priority":3}'
```

Bash:

```bash
curl -X POST http://127.0.0.1:8000/predict \
  -H 'Content-Type: application/json' \
  -d '{"estimated_minutes":60,"difficulty":2,"priority":3}'
```

Expected JSON response (verified prediction value):

```json
{"prediction": 1}
```

### Container management

```bash
docker compose ps
docker compose logs api
docker compose down
```

The API is bound to `127.0.0.1:8000` on the host. SQLite data is stored in the named volume `task_data`, mounted at `/data`. The `DB_PATH` environment variable selects the database location (`/data/tasks.db` inside Compose).

`docker compose down` preserves the volume. **Do not use `docker compose down -v` unless you intend to delete the stored database.**

## Architecture

```mermaid
flowchart TD
    C[HTTP Client / Swagger UI] --> A[FastAPI]
    A --> V[Pydantic Validation]
    V --> T[Task CRUD]
    T --> D[(SQLite)]
    V --> P[Inference Service]
    P --> F[Pandas DataFrame]
    F --> M[Decision Tree Classifier]
    M --> R[JSON Prediction]
```

The API layer handles routing and request validation. Database operations and ML inference are separate responsibilities. The model is loaded from a path relative to the inference module, rather than the process working directory. Inference does not retrain the model or modify stored tasks.

## API Reference

| Method | Endpoint | Description | Success status |
|---|---|---|---|
| GET | `/tasks` | Retrieve all tasks | 200 |
| POST | `/tasks` | Create a task | 201 |
| PUT | `/tasks/{task_id}` | Update a task | 200 |
| DELETE | `/tasks/{task_id}` | Delete a task | 200 |
| POST | `/predict` | Predict on-time completion | 200 |

### Create a task

`POST /tasks`

```json
{
  "title": "Develop API authentication",
  "done": false
}
```

Example response:

```json
{
  "id": 1,
  "title": "Develop API authentication",
  "done": false
}
```

Task titles must contain at least three characters after trimming whitespace. `done` defaults to `false`. Updating or deleting a nonexistent task returns HTTP 404.

### Predict task completion

`POST /predict` accepts three required integer-valued features:

| Field | Accepted range |
|---|---|
| `estimated_minutes` | 15–120 |
| `difficulty` | 1–3 |
| `priority` | 1–3 |

The response contains a binary class: `0` means predicted not to finish on time; `1` means predicted to finish on time.

Missing required fields, unparseable integer values and out-of-range inputs produce structured HTTP 422 validation errors. Predictions are estimates, not guarantees.

## Machine Learning

### Dataset and training

The reproducible dataset contains 200 synthetic task records generated with a fixed random seed, rule-based labels and random label noise. The input features are `estimated_minutes`, `difficulty` and `priority`; the binary target is `completed_on_time`. Task identifiers are excluded from the training features.

| Configuration | Value |
|---|---|
| Training / test split | 160 / 40 (stratified 80/20) |
| Algorithm | `DecisionTreeClassifier` |
| Split criterion | Gini impurity |
| Maximum depth | 3 |
| Random state | 42 |
| Trained tree | Depth 3, 8 leaves |
| Serialization | Joblib |

### Evaluation

| Metric | Result |
|---|---:|
| Majority-class baseline | 60% |
| Training accuracy | 85.625% |
| Held-out test accuracy | 82.5% |
| Correct test predictions | 33/40 |
| Improvement over baseline | 22.5 percentage points |
| Train–test accuracy gap | 3.125 percentage points |

Confusion matrix (rows = actual class, columns = predicted class):

| | Predicted 0 | Predicted 1 |
|---|---:|---:|
| Actual 0 | 11 | 5 |
| Actual 1 | 2 | 22 |

![Trained decision tree](ai/data/decision_tree.png)

**Model limitations:** These results measure performance on synthetic data, not real-world task completion. The test set contains only 40 samples. The model does not account for developer experience, task descriptions or unexpected events, and the current tree does not split on priority. It does not learn automatically from API requests.

### Reproduce training (optional)

With the local Python environment configured, run from the repository root:

```bash
python ai/generate_data.py
python ai/train_model.py
python ai/evaluate_model.py
```

Create `ai/models/` first if missing. Close any Matplotlib visualization windows to allow the scripts to finish. Evaluation currently imports the training script, which can retrain the model and display a plot. Only deserialize trusted Joblib files using compatible library versions.

## Local Development

Python 3.14 is required for the documented local environment.

```bash
python -m venv .venv
```

Activate the environment:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# Linux / macOS
source .venv/bin/activate
```

From the repository root:

```bash
python -m pip install -r requirements.txt
python bd.py
python -m uvicorn main:app
```

The API is available at `http://127.0.0.1:8000`. Stop the Compose service first if it is using port 8000. The default local database is `tasks.db` alongside `bd.py`, unless `DB_PATH` is set. The tracked model artifact is required at `ai/models/decision_tree.joblib`.

## Testing and CI

```bash
python -m pytest -v
```

Tests use FastAPI TestClient without requiring a running HTTP server. Database-dependent tests use temporary SQLite databases and pytest fixtures to isolate test data from the application database.

| Test area | Passed |
|---|---:|
| Task CRUD and input validation | 7 |
| Valid prediction inputs | 2 |
| Invalid prediction inputs | 4 |
| **Total** | **13** |

Latest verified local regression run (15 December 2026):

```text
13 passed in 7.20s
```

Environment: Windows, Python 3.14.7, pytest 9.2.0.

Container smoke tests also verified a successful image build (14/14 build steps), a prediction of `1` for input `(60, 2, 3)` and retrieval of an existing SQLite task after the rebuild. The newly added `.dockerignore` has not yet been verified in a subsequent build.

GitHub Actions installs dependencies and runs pytest on an Ubuntu runner with Python 3.14 for pushes to `main`. The last verified published workflow was [CloudTask CI](https://github.com/khalil-hamrouni/cloudtask-api/actions), run #5, commit `d7a290a` (success, 43 seconds). CI verification of the latest local improvements is pending publication. The workflow does not currently build or test the Docker image.

## Project Structure

```text
cloudtask-api/
├── .github/workflows/ci.yml
├── ai/
│   ├── data/                    # Synthetic datasets and visualizations
│   ├── models/
│   │   └── decision_tree.joblib # Trained model artifact
│   ├── predictor.py             # Runtime inference
│   ├── generate_data.py
│   ├── split_data.py
│   ├── train_model.py
│   ├── evaluate_model.py
│   ├── load_model.py
│   ├── analyze_data.py
│   ├── clean_data.py
│   └── visualize_data.py
├── main.py                      # API routes and schemas
├── bd.py                        # SQLite configuration and initialization
├── test_main.py                  # Automated integration tests
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── .dockerignore
├── .gitignore
└── README.md
```

## Technology Stack

| Layer | Technologies |
|---|---|
| Backend | Python, FastAPI, Uvicorn, Pydantic |
| Storage | SQLite |
| Machine learning | Pandas, scikit-learn, Joblib, Matplotlib |
| Testing | pytest, FastAPI TestClient, HTTPX |
| DevOps | Docker, Docker Compose, GitHub Actions |

## Current Scope and Next Steps

CloudTask is a locally tested portfolio project, not a production service. Authentication, production deployment and real-world ML validation are not implemented or established. The documented setup still needs a fresh-checkout verification; the latest local improvements need remote CI verification. Additional test coverage for missing task IDs and other edge cases, container CI, dependency portability and a pre-publication security review remain future work.

## Author

Mohamed Khalil Hamrouni — [GitHub](https://github.com/khalil-hamrouni)
