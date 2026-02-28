# Lemonade API

Simple Django REST API project for the Lemonade interview. API-only (no front-end); use Django Admin for back-office and curl (or any HTTP client) for the API.

## Setup

Requires [uv](https://docs.astral.sh/uv/). From the project root:

```bash
uv sync
uv run python manage.py migrate
```

Optional: create a superuser for Django Admin:

```bash
uv run python manage.py createsuperuser
```

## Run

```bash
uv run python manage.py runserver
```

Server runs at `http://127.0.0.1:8000/`.

## API (curl)

Base URL: `http://127.0.0.1:8000/api/v1/`

### Bash

```bash
# List items
curl -s http://127.0.0.1:8000/api/v1/items/

# Create item
curl -s -X POST http://127.0.0.1:8000/api/v1/items/ -H "Content-Type: application/json" -d '{"name": "My Item", "description": "Optional description"}'

# Get one item
curl -s http://127.0.0.1:8000/api/v1/items/1/

# Update item (PATCH)
curl -s -X PATCH http://127.0.0.1:8000/api/v1/items/1/ -H "Content-Type: application/json" -d '{"name": "Updated name"}'

# Delete item
curl -s -X DELETE http://127.0.0.1:8000/api/v1/items/1/
```

### PowerShell

Use `curl.exe` so the real curl runs (not the `Invoke-WebRequest` alias). Escape double quotes in JSON: `\"`.

```powershell
# List items
curl.exe -s http://127.0.0.1:8000/api/v1/items/

# Create item
curl.exe -s -X POST http://127.0.0.1:8000/api/v1/items/ -H "Content-Type: application/json" -d '{\"name\": \"My Item\", \"description\": \"Optional description\"}'

# Get one item
curl.exe -s http://127.0.0.1:8000/api/v1/items/1/

# Update item (PATCH)
curl.exe -s -X PATCH http://127.0.0.1:8000/api/v1/items/1/ -H "Content-Type: application/json" -d '{\"name\": \"Updated name\"}'

# Delete item
curl.exe -s -X DELETE http://127.0.0.1:8000/api/v1/items/1/
```

## Admin

- URL: http://127.0.0.1:8000/admin/
- Log in with the superuser created above.

## Tests

```bash
uv run pytest
```

With coverage:

```bash
uv run pytest --cov=items --cov-report=term
```

## Project layout

- `config/` – Django project settings and root URLs
- `items/` – Example app: `Item` model, REST endpoints, Pydantic schemas
- `manage.py` – Django CLI

API uses Pydantic for request/response bodies (no DRF serializers). Add new apps under the project root and include them in `config/urls.py` under `api/v1/` as needed.
