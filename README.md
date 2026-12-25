# Calculator Microservices Project

Five independent FastAPI services expose calculator operations. Each service stores its own calculation history in a separate logical MongoDB database. Docker Compose runs the five API containers and one shared MongoDB 8.0 container.

## Services

| Service | Host URL | Operation | Database |
|---|---|---|---|
| app1 | http://127.0.0.1:8001 | `POST /add` | `app1_db` |
| app2 | http://127.0.0.1:8002 | `POST /subtract` | `app2_db` |
| app3 | http://127.0.0.1:8003 | `POST /multiply` | `app3_db` |
| app4 | http://127.0.0.1:8004 | `POST /calculate` (add + subtract) | `app4_db` |
| app5 | http://127.0.0.1:8005 | `POST /calculate` (add + subtract + multiply) | `app5_db` |

Every API also provides `GET /health`, `GET /history?limit=50`, and Swagger UI at `/docs`.

## Project structure

- `calculator/`: reusable arithmetic package.
- `app1/` through `app5/`: independent FastAPI applications, database helpers, dependencies, and Dockerfiles.
- `tests/`: calculator unit tests and API tests. API tests mock the persistence boundary so they run without a local MongoDB instance.
- `.github/workflows/`: five app-specific CI/CD workflows.
- `docker-compose.yml`: five API services plus one MongoDB service.

## 1. Configure local environment

Copy the example environment file:

```powershell
Copy-Item .env.example .env
```

If port `27017` is already in use on your computer, change `MONGO_PORT` in `.env` to an available port (for example `27018`). For running Python directly on Windows, also change `MONGO_URI` to `mongodb://127.0.0.1:27018`. Docker Compose maps that host port to MongoDB's internal port `27017`; the API containers communicate with MongoDB using `mongodb:27017`.

Do not commit `.env`. It may contain local credentials or configuration.

## 2. Build and start all containers

Run these commands from the project root:

```powershell
docker compose config
docker compose up --build -d
docker compose ps
```

Wait until MongoDB is healthy and all five APIs show as running/healthy.

View logs:

```powershell
docker compose logs -f
```

Stop containers (preserves the database volume):

```powershell
docker compose down
```

Stop containers and delete database data (destructive):

```powershell
docker compose down -v
```

## 3. Verify the APIs

Open Swagger:

- http://127.0.0.1:8001/docs
- http://127.0.0.1:8002/docs
- http://127.0.0.1:8003/docs
- http://127.0.0.1:8004/docs
- http://127.0.0.1:8005/docs

Example requests:

```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8001/add -ContentType "application/json" -Body '{"a":10,"b":5}'
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8002/subtract -ContentType "application/json" -Body '{"a":10,"b":5}'
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8003/multiply -ContentType "application/json" -Body '{"a":10,"b":5}'
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8004/calculate -ContentType "application/json" -Body '{"a":10,"b":5}'
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8005/calculate -ContentType "application/json" -Body '{"a":10,"b":5}'
```

Check history, for example:

```powershell
Invoke-RestMethod http://127.0.0.1:8001/history
```

Run the end-to-end client after all APIs are available:

```powershell
python -m pip install -r requirements.txt
python client.py
```

## 4. Run tests and quality gates locally

Create and activate a project virtual environment if needed:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
python -m pip install -e .
```

Run tests:

```powershell
python -m pytest -v
```

Run the CI quality gates:

```powershell
ruff check app1 app2 app3 app4 app5 calculator tests
ruff format --check app1 app2 app3 app4 app5 calculator tests
bandit -r app1 app2 app3 app4 app5 calculator -q
pip-audit
```

Lint each Dockerfile with Hadolint (requires Docker):

```powershell
1..5 | ForEach-Object { docker run --rm -i hadolint/hadolint < ".\app$_\Dockerfile" }
```

Scan built images with Trivy (requires Trivy installed locally):

```powershell
1..5 | ForEach-Object { trivy image --ignore-unfixed --severity HIGH,CRITICAL "calculator-app$_`:local" }
```

## 5. GitHub Actions

Each workflow runs app-specific lint, format, security, dependency, Dockerfile, and test checks, then builds and smoke-tests the corresponding image. Pushes to `main` publish images to GHCR when the workflow permissions allow it.

Workflow files:

- `.github/workflows/app1-ci-cd.yml`
- `.github/workflows/app2-ci-cd.yml`
- `.github/workflows/app3-ci-cd.yml`
- `.github/workflows/app4-ci-cd.yml`
- `.github/workflows/app5-ci-cd.yml`

Trivy is configured to fail the image scan when fixable HIGH or CRITICAL findings are present. The CI smoke test also checks the live API against MongoDB.

## Notes

- The five applications use one MongoDB server but separate databases. This is intentional and avoids running five redundant MongoDB containers.
- The Dockerfiles use multi-stage builds and run the application as a non-root user.
- The `.env` file is local configuration and is not included in the distributed project archive.
