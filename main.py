from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="SentinelAPI")


@app.get("/")
def home():
    return {
        "message": "Hello, SentinelAPI!",
        "status": "OK"
    }
    

import os
from starlette.middleware.sessions import SessionMiddleware
from auth import router as auth_router
app.add_middleware(SessionMiddleware, secret_key=os.environ.get("SECRET_KEY") or os.urandom(24).hex())
app.include_router(auth_router)
from dashboard import router as dashboard_router
app.include_router(dashboard_router)

from fastapi.responses import FileResponse

@app.get("/app")
def front_page():
    return FileResponse("index.html")

from volume import record_request

@app.middleware("http")
async def count_requests(request, call_next):
    record_request(request.client.host)
    return await call_next(request)

from ingest import router as ingest_router
app.include_router(ingest_router)
