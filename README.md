# NextStep — Back-End

Front-end: [NextStep-FrontEnd](https://github.com/PierreBDL/NextStep-FrontEnd)

REST API for NextStep, a platform to centralize and track internship and work-study applications.

Built with **FastAPI**, **SQLAlchemy (async)** and **PostgreSQL**.

## Requirements

- Python 3.14
- Docker + Docker Compose

## Installation

```bash
git clone https://github.com/PierreBDL/NextStep-BackEnd.git
cd NextStep-BackEnd

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
```

Then edit `.env` and set a real `SECRET_KEY`:

```bash
openssl rand -hex 32
```

## Running the project

Start the database:

```bash
docker compose up -d
```

Start the API:

```bash
fastapi dev app/main.py
```

- API: http://localhost:8000
- Interactive docs (Swagger): http://localhost:8000/docs
- Health check: http://localhost:8000/health

## Environment variables

| Variable | Description |
|---|---|
| `POSTGRES_USER` / `POSTGRES_PASSWORD` / `POSTGRES_DB` | PostgreSQL credentials (used by Docker and the API) |
| `POSTGRES_HOST` | PostgreSQL host (default `localhost`) |
| `POSTGRES_PORT` | PostgreSQL port (`5433` locally) |
| `FRONT_URL` | Front-end URL allowed by CORS |
| `SECRET_KEY` | Key used to sign JWT tokens |
| `ALGORITHM` | JWT algorithm (default `HS256`) |
| `TOKEN_EXPIRE_MIN` | Token lifetime in minutes (default `30`) |

The database connection URL is built automatically from the `POSTGRES_*` variables.

## Project structure

```
app/
├── main.py          # FastAPI app, CORS, lifespan, routes
├── database.py      # async engine, session, Base
└── core/
    └── config.py    # settings loaded from .env
```