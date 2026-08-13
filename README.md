# Hospital Appointment Management API

FastAPI + SQLAlchemy + Alembic project implementing the assignment requirements.

## Endpoints

### Patients
- GET `/patients`
- POST `/patients`
- GET `/patients/{id}`

### Doctors
- GET `/doctors`
- POST `/doctors`
- GET `/doctors/{id}`

### Appointments
- GET `/appointments`
- POST `/appointments`
- GET `/appointments/{id}`

Appointment overlap rule:
`existing_start < new_end AND existing_end > new_start`

## Local setup

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs

## Tests

```bash
pytest --cov=app --cov-report=term-missing --cov-fail-under=85
ruff check app tests
bandit -r app -ll
```

## Docker

```bash
docker build -t hospital-appointment-api .
docker run --rm -p 8000:8000 hospital-appointment-api
```

## Docker Hub

Create GitHub repository secrets:
- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`

Push to `main`. GitHub Actions runs linting, tests/coverage, Bandit, then publishes the image.
