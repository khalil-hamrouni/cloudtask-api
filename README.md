# CloudTask API

A RESTful task management API with integrated machine learning inference, built using FastAPI, SQLite and scikit-learn.

CloudTask API combines task management, input validation, persistent storage, automated testing and machine learning to predict whether a task is likely to be completed on time.

## Features

- RESTful task management with CRUD operations.
- SQLite database with environment-based configuration.
- Machine learning inference through a dedicated prediction endpoint.
- Input validation using Pydantic.
- Model persistence and reusable inference service.
- Automated API testing with pytest and FastAPI TestClient.
- Continuous integration with GitHub Actions.
- Docker Compose configuration and persistent database storage.
- Interactive API documentation with Swagger UI and ReDoc.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python 3.14 | Application development |
| FastAPI | REST API framework |
| Uvicorn | ASGI server |
| SQLite | Data persistence |
| Pydantic | Schema validation |
| Pandas | Data processing |
| Scikit-learn | Machine learning |
| Joblib | Model serialization |
| Matplotlib | Data visualization |
| Pytest | Automated testing |
| HTTPX | HTTP testing |
| Docker & Compose | Containerization |
| GitHub Actions | Continuous integration |

## Architecture

```text
Client
  |
  v
FastAPI
  |
  +-- Task Management
  |     |
  |     +-- SQLite Database
  |
  +-- Prediction Endpoint
        |
        +-- Pydantic Validation
        |
        +-- Inference Service
              |
              +-- Pandas DataFrame
              |
              +-- Decision Tree Model
              |
              +-- Prediction Response
```

The inference service is separated from the API layer. The trained model is loaded once per application process and reused across prediction requests, avoiding repeated disk access and model training.

## Project Structure

```text
cloudtask-api/
├── .github/
│   └── workflows/
│       └── ci.yml
├── ai/
│   ├── data/
│   ├── models/
│   │   └── decision_tree.joblib
│   ├── analyze_data.py
│   ├── clean_data.py
│   ├── visualize_data.py
│   ├── generate_data.py
│   ├── split_data.py
│   ├── train_model.py
│   ├── evaluate_model.py
│   ├── load_model.py
│   └── predictor.py
├── main.py
├── bd.py
├── test_main.py
├── requirements.txt
├── Dockerfile
├── compose.yaml
├── .gitignore
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.14
- Git
- Access to the repository

### Installation

Clone the repository and navigate to its root directory.

```bash
git clone https://github.com/khalil-hamrouni/cloudtask-api.git
cd cloudtask-api
```

Create a virtual environment.

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

Or on Linux and macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Initialize the database:

```bash
python bd.py
```

### Model Preparation

The prediction endpoint requires the trained model artifact:

```text
ai/models/decision_tree.joblib
```

If the artifact is unavailable, create the `ai/models/` directory, generate the dataset and train the model from the repository root.

```bash
python ai/generate_data.py
python ai/train_model.py
```

Close the visualization window if the training script displays one.

Only load trusted Joblib artifacts and use compatible dependency versions.

### Run the Application

```bash
python -m uvicorn main:app
```

The API is available at:

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

Run the application from the repository root because the current model path is relative to the working directory.

## API Reference

| Method | Endpoint | Description |
|---|---|---|
| GET | `/tasks` | Retrieve all tasks |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{task_id}` | Update a task |
| DELETE | `/tasks/{task_id}` | Delete a task |
| POST | `/predict` | Predict task completion on time |

### Create a Task

**POST /tasks**

```json
{
  "title": "Develop authentication API",
  "done": false
}
```

Example response — HTTP 201:

```json
{
  "id": 1,
  "title": "Develop authentication API",
  "done": false
}
```

### Predict Task Completion

**POST /predict**

Request body:

```json
{
  "estimated_minutes": 60,
  "difficulty": 2,
  "priority": 3
}
```

Verified response — HTTP 200:

```json
{
  "prediction": 1
}
```

| Prediction | Interpretation |
|---|---|
| 0 | Task is predicted not to finish on time |
| 1 | Task is predicted to finish on time |

The prediction endpoint performs inference independently of the task database. It does not create or update stored tasks.

### Input Validation

| Field | Type | Accepted range |
|---|---|---|
| estimated_minutes | Integer | 15–120 |
| difficulty | Integer | 1–3 |
| priority | Integer | 1–3 |

All prediction fields are required.

Missing fields, invalid types and out-of-range values return HTTP 422 with structured validation errors.

Task titles must contain at least three characters after whitespace trimming. The `done` field defaults to `false`.

## Machine Learning

### Dataset

The model is trained on a reproducible synthetic dataset containing 200 task records.

| Column | Role | Description |
|---|---|---|
| task_id | Identifier | Unique task identifier |
| estimated_minutes | Feature | Estimated completion time |
| difficulty | Feature | Task difficulty |
| priority | Feature | Task priority |
| completed_on_time | Target | Binary completion label |

The dataset generation process uses a fixed random seed and a rule-based labeling mechanism with random label noise.

The dataset is divided into stratified training and testing subsets.

| Subset | Samples | Percentage |
|---|---:|---:|
| Training | 160 | 80% |
| Testing | 40 | 20% |

No overlapping samples were found between the training and testing subsets.

### Model Configuration

| Parameter | Value |
|---|---|
| Algorithm | DecisionTreeClassifier |
| Criterion | Gini impurity |
| Maximum depth | 3 |
| Random state | 42 |
| Actual tree depth | 3 |
| Number of leaves | 8 |

The trained model is serialized using Joblib and reused by the inference service without retraining for each request.

### Model Evaluation

| Metric | Result |
|---|---:|
| Majority-class baseline | 60% |
| Training accuracy | 85.625% |
| Test accuracy | 82.5% |
| Correct test predictions | 33/40 |
| Incorrect test predictions | 7/40 |
| Generalization gap | 3.125 percentage points |
| Improvement over baseline | 22.5 percentage points |

Confusion matrix:

| Actual / Predicted | Class 0 | Class 1 |
|---|---:|---:|
| Class 0 | 11 | 5 |
| Class 1 | 2 | 22 |

The reported metrics describe performance on the synthetic test dataset and do not establish real-world predictive accuracy.

### Decision Tree Visualization

![Decision Tree](ai/data/decision_tree.png)

### Inference Pipeline

```text
JSON Request
     |
Pydantic Validation
     |
Feature Extraction
     |
Pandas DataFrame
     |
DecisionTreeClassifier.predict()
     |
NumPy Output Conversion
     |
JSON Response
```

## Testing

Run the complete test suite:

```bash
python -m pytest -v
```

Run valid prediction tests:

```bash
python -m pytest -v test_main.py::test_predict_valid_input
```

Run invalid prediction tests:

```bash
python -m pytest -v test_main.py::test_predict_invalid_input
```

### Automated Test Coverage

| Area | Coverage |
|---|---|
| Task creation | Successful creation and response validation |
| Task retrieval | List retrieval and persistence |
| Task validation | Missing and whitespace-only titles |
| Prediction | Both binary prediction classes |
| Missing features | Required field validation |
| Invalid types | Integer parsing validation |
| Invalid ranges | Minimum and maximum constraints |
| Error responses | HTTP status, error location and error type |

Database-dependent tests use isolated temporary SQLite databases through pytest fixtures and monkeypatching.

Prediction tests use FastAPI TestClient and the trained model artifact without requiring a running Uvicorn server.

### Verified Test Results

| Test suite | Passed | Failed | Duration |
|---|---:|---:|---:|
| Valid prediction inputs | 2 | 0 | 2.76s |
| Invalid prediction inputs | 4 | 0 | 8.73s |

These prediction tests were verified in separate executions on Windows using Python 3.14.7 and pytest 9.2.0.

The previous backend regression suite contained five passing tests. A combined regression run after the AI integration remains pending verification.

## Continuous Integration

GitHub Actions automatically executes the test suite on pushes to the `main` branch.

```text
Push to main
     |
Checkout source code
     |
Set up Python 3.14
     |
Install dependencies
     |
Run pytest
     |
Report results
```

| Configuration | Value |
|---|---|
| Workflow | CloudTask CI |
| File | `.github/workflows/ci.yml` |
| Runner | ubuntu-latest |
| Trigger | Push to main |
| Test command | `python -m pytest -v` |

The latest previously verified CI run completed successfully in 47 seconds at commit `ea7bc4c`.

CI execution for the new inference implementation remains pending.

[GitHub Actions](https://github.com/khalil-hamrouni/cloudtask-api/actions)

## Docker and Persistent Storage

The existing Docker Compose configuration provides an API service with persistent SQLite storage through a named volume.

| Configuration | Value |
|---|---|
| Service | api |
| Host address | 127.0.0.1 |
| Port | 8000 |
| Database environment variable | DB_PATH |
| Container database path | /data/tasks.db |
| Named volume | task_data |
| Mount point | /data |

Database persistence was previously verified through container removal and recreation.

### Container Integration Status

The existing Docker configuration was validated for the original task management API.

The current Docker image configuration must be updated to include the AI inference module and trained model artifact before the integrated application can be considered container-ready.

Local Python execution is the recommended method for running the current AI implementation.

After container integration is updated and verified, the intended Compose startup command is:

```bash
docker compose up --build -d
```

Removing containers with `docker compose down` preserves the named database volume. Using `docker compose down -v` also removes the volume and can delete stored data.

## Limitations

- The machine learning model is trained on synthetic data rather than real task completion records.
- Predictive performance has not been validated on real-world data.
- The model uses a limited feature set and cannot account for developer experience, task descriptions or unexpected events.
- Although priority is accepted as an input feature, it is not used in the current trained tree's decision nodes.
- Predictions represent estimated outcomes rather than guarantees.
- The model does not automatically learn from incoming requests.
- Automated update and delete tests remain outstanding.
- Full regression testing and CI verification for the integrated AI implementation remain pending.
- Model artifact paths and dependency management require further portability improvements.
- Docker integration for the inference service remains unverified.
- Production deployment is not configured.

## Roadmap

- Complete combined API regression testing.
- Improve model artifact and dependency management.
- Integrate the inference service into the Docker image.
- Verify the updated CI pipeline.
- Add automated coverage for task updates and deletions.
- Evaluate the model using real-world task data.
- Prepare a reproducible deployment environment.

## Project Status

**In Development**

The task management backend and local machine learning inference endpoint have been implemented and tested. Production readiness and real-world model reliability have not yet been established.

## Author

**Mohamed Khalil Hamrouni**

[GitHub](https://github.com/khalil-hamrouni)