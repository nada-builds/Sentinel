from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="SentinelAPI")

@app.get("/")
def home():
    return {
        "message": "Hello, SentinelAPI!",
        "status": "OK"
    }
@app.get("/users")
def get_users():
    return {
        "users": [
            {"id": 1, "name": "Nada"},
            {"id": 2, "name": "Ayoub"}
        ]
    }
class UserCreate(BaseModel):
    name:str 
    
@app.post("/users")
def create_user(user:UserCreate):
    return {
        "message": "User created successfully",
        "user": {
            "id": 3,
            "name": "New User"
        }
    }
