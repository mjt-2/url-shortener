# URL Shortener

Built with FastAPI, PostgreSQL, and Redis. Submit a long URL, get a short one back. Visit the short URL and get redirected.

## Stack
- FastAPI
- PostgreSQL
- Redis
- SQLAlchemy
- Pydantic

## How it works

Long URLs get saved to PostgreSQL which assigns each one an ID. That ID gets converted to a short code using Base62 encoding. On redirect, Redis is checked first — if it's cached there it gets served instantly, otherwise it hits PostgreSQL and caches the result for next time.

## Endpoints

`POST /shorten` — submit a long URL, get back a short code

`GET /{short_code}` — redirects to the original URL

## Running locally

```bash
pip install fastapi uvicorn redis psycopg2-binary sqlalchemy python-dotenv
```

Add a `.env` file:
```
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/url_shortener
REDIS_URL=redis://localhost:6379
```

```bash
uvicorn main:app --reload
```

API docs at `http://localhost:8000/docs`
