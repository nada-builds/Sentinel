from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="SentinelAPI")

users =[
    {"id": 1, "name": "Nada"},
{"id": 2, "name": "Rania"},
]

@app.get("/")
def home():
    return {
        "message": "Hello, SentinelAPI!",
        "status": "OK"
    }
@app.get("/users")
def get_users():
    return {"users": users  }
class UserCreate(BaseModel):
    name:str 
    
@app.post("/users")
def create_user(user: UserCreate):
    new_user = {"id": len(users) + 1, "name": user.name}
    users.append(new_user)
    return {"message": "User created successfully", "user": new_user}

import os
from starlette.middleware.sessions import SessionMiddleware
from auth import router as auth_router
app.add_middleware(SessionMiddleware, secret_key=os.environ.get("SECRET_KEY") or os.urandom(24).hex())
app.include_router(auth_router)

import os
from starlette.middleware.sessions import SessionMiddleware
from auth import router as auth_router
app.add_middleware(SessionMiddleware, secret_key=os.environ.get("SECRET_KEY") or os.urandom(24).hex())
app.include_router(auth_router)

import os
from starlette.middleware.sessions import SessionMiddleware
from auth import router as auth_router
app.add_middleware(SessionMiddleware, secret_key=os.environ.get("SECRET_KEY") or os.urandom(24).hex())
app.include_router(auth_router)

import os
from starlette.middleware.sessions import SessionMiddleware
from auth import router as auth_router
app.add_middleware(SessionMiddleware, secret_key=os.environ.get("SECRET_KEY") or os.urandom(24).hex())
app.include_router(auth_router)

from fastapi.responses import FileResponse

@app.get("/app")
def front_page():
    return FileResponse("index.html")
