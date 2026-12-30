# SENTINEL

An application security monitoring platform, built as a portfolio project with AI assistance.

## Detection rules
- Brute force: 5 failed logins from one IP in 5 minutes
- Access denied: blocked attempts to reach admin pages
- High volume: more than 100 requests from one IP in a minute

## Tech stack
Python, FastAPI, SQLAlchemy, SQLite, pytest

## Run it
    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    uvicorn main:app

Open http://127.0.0.1:8000/app to register and log in.

## Test it
    python3 -m pytest

## Planned
PostgreSQL and Docker

## Limitations
The request counter is kept in memory and resets on restart.
