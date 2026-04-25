# Hotel API

A starter FastAPI service for a hotel product with health and room management endpoints.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for Swagger UI.

## Test

```bash
pytest -q
```

## Build Docker image

```bash
docker build -t hotel-api:local .
docker run --rm -p 8000:8000 hotel-api:local
```

## Deploy (Render)

This repo includes `render.yaml`. To deploy:
1. Create a new Render Blueprint instance from this repository.
2. Render will build from the `Dockerfile` and expose port `8000`.
3. Verify deployment by calling `/health`.
