# Calculator Microservices Project

This project demonstrates Python modules, reusable custom packages, independent FastAPI services, Docker containerization, Docker Compose orchestration, and API verification using `requests`.

A shared `calculator` package provides `add`, `sub`, and `multiply`, and five independent FastAPI backend applications reuse it across separate containers and virtual environments.

## 1. Technologies Used

- Python 3.13
- FastAPI & Uvicorn
- Pydantic v2
- Requests
- Docker & Docker Compose
- Git and GitHub

## 2. Project Structure

```text
calculator_project/
├── calculator/
│   ├── __init__.py
│   ├── addition.py
│   ├── subtraction.py
│   └── multiplication.py
├── app1/
│   ├── __init__.py
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── app2/
│   ├── __init__.py
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── app3/
│   ├── __init__.py
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── app4/
│   ├── __init__.py
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── app5/
│   ├── __init__.py
│   ├── Dockerfile
│   ├── main.py
│   └── requirements.txt
├── tests/
│   └── test_calculator.py
├── client.py
├── docker-compose.yml
├── my_cal.py
├── notes.pdf
├── pyproject.toml
├── requirements.txt
├── .dockerignore
├── .gitignore
└── README.md
```

**Note:** Virtual environment folders (`.venv/`), caches (`__pycache__/`), and build artifacts (`*.egg-info/`) are excluded from Git and Docker build contexts.

## 3. Services and API Endpoints

All endpoints accept JSON payloads with integer or floating-point numbers (`a` and `b`).

| Service | Default Port | Health Check | Calculation Endpoint | Sample Response for `{"a": 10, "b": 5}` |
|---|---:|---|---|---|
| `app1` | `8001` | `GET /health` | `POST /add` | `{"service": "app1", "result": 15}` |
| `app2` | `8002` | `GET /health` | `POST /subtract` | `{"service": "app2", "result": 5}` |
| `app3` | `8003` | `GET /health` | `POST /multiply` | `{"service": "app3", "result": 50}` |
| `app4` | `8004` | `GET /health` | `POST /calculate` | `{"service": "app4", "addition": 15, "subtraction": 5}` |
| `app5` | `8005` | `GET /health` | `POST /calculate` | `{"service": "app5", "addition": 15, "subtraction": 5, "multiplication": 50}` |

Interactive Swagger UI docs are available at `http://127.0.0.1:<port>/docs` for each running service.

## 4. Running with Docker Compose

Build and start all five containers:

```powershell
docker compose up -d --build
```

Check container status and health checks:

```powershell
docker compose ps
```

Stop and remove the containers:

```powershell
docker compose down
```

### Overriding host ports

If ports `8001`–`8005` are already in use on your machine, override them with environment variables:

```powershell
$env:APP1_PORT="8101"
$env:APP2_PORT="8102"
$env:APP3_PORT="8103"
$env:APP4_PORT="8104"
$env:APP5_PORT="8105"
docker compose up -d --build
```

## 5. Running Locally with Virtual Environments

### Step 1: Clone the repository

```bash
git clone https://github.com/Gowthami-LP/calculator_project.git
cd calculator_project
```

### Step 2: Create per-app virtual environments

```powershell
py -m venv app1/.venv
py -m venv app2/.venv
py -m venv app3/.venv
py -m venv app4/.venv
py -m venv app5/.venv
```

### Step 3: Install dependencies and the shared `calculator` package

```powershell
.\app1\.venv\Scripts\python.exe -m pip install -r .\app1\requirements.txt -e .
.\app2\.venv\Scripts\python.exe -m pip install -r .\app2\requirements.txt -e .
.\app3\.venv\Scripts\python.exe -m pip install -r .\app3\requirements.txt -e .
.\app4\.venv\Scripts\python.exe -m pip install -r .\app4\requirements.txt -e .
.\app5\.venv\Scripts\python.exe -m pip install -r .\app5\requirements.txt -e .
```

### Step 4: Start each FastAPI service (separate terminals)

```powershell
.\app1\.venv\Scripts\python.exe -m uvicorn app1.main:app --reload --port 8001
.\app2\.venv\Scripts\python.exe -m uvicorn app2.main:app --reload --port 8002
.\app3\.venv\Scripts\python.exe -m uvicorn app3.main:app --reload --port 8003
.\app4\.venv\Scripts\python.exe -m uvicorn app4.main:app --reload --port 8004
.\app5\.venv\Scripts\python.exe -m uvicorn app5.main:app --reload --port 8005
```

## 6. Running the Client Application

Install the root dependency (preferably in a root `.venv`):

```powershell
python -m pip install -r requirements.txt
```

With all five backend services running, run:

```powershell
python client.py
```

`client.py` calls `GET /health` and the calculation `POST` endpoint on all five services, verifies the responses, and exits with status `1` if any check fails.

If you overrode ports in Docker Compose, pass the same `APP1_PORT`–`APP5_PORT` (or `APP1_URL`–`APP5_URL`) environment variables before running `python client.py`.

## 7. Running Tests and the Sample Script

Run the unit tests for the `calculator` package:

```powershell
python -m unittest discover -s tests -v
```

Run the standalone calculator example:

```powershell
python my_cal.py
```
