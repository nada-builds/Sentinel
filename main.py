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
