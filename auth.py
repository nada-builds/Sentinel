from limiter import check, failed
from detection import record_failure
import hashlib, hmac, os
from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, Field, ConfigDict
from sqlalchemy.orm import Session
from models import engine, User

router = APIRouter()

class Credentials(BaseModel):
    model_config = ConfigDict(extra="forbid")

    email: str
    password: str = Field(min_length=8)

def hash_password(password, salt):
    return hashlib.scrypt(password.encode(), salt=salt, n=2**14, r=8, p=1).hex()

@router.post("/register")
def register(data: Credentials):
    with Session(engine) as db:
        if db.query(User).filter_by(email=data.email).first():
            raise HTTPException(409, "Email already registered")
        salt = os.urandom(16)
        stored = salt.hex() + ":" + hash_password(data.password, salt)
        db.add(User(email=data.email, password_hash=stored))
        db.commit()
    return {"message": "Registered"}

@router.post("/login")
def login(data: Credentials, request: Request):
    who = (request.client.host, data.email)
    check(who)
    with Session(engine) as db:
        user = db.query(User).filter_by(email=data.email).first()
        if user:
            salt, saved = user.password_hash.split(":")
            attempt = hash_password(data.password, bytes.fromhex(salt))
            if hmac.compare_digest(attempt, saved):
                request.session["user_id"] = user.id
                return {"message": "Logged in"}
    record_failure(request.client.host)
    failed(who)
    raise HTTPException(401, "Wrong email or password")

@router.post("/logout")
def logout(request: Request):
    request.session.clear()
    return {"message": "Logged out"}
