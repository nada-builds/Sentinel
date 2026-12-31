import hashlib
from typing import Literal
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session
from models import engine, ApiKey, Event

router = APIRouter()

class EventIn(BaseModel):
    event_type: Literal["login_failed", "access_denied"]
    source_ip: str

def hash_key(key):
    return hashlib.sha256(key.encode()).hexdigest()

@router.post("/events", status_code=201)
def receive(event: EventIn, x_api_key: str = Header()):
    with Session(engine) as db:
        key = db.query(ApiKey).filter_by(key_hash=hash_key(x_api_key)).first()
        if not key:
            raise HTTPException(401, "Invalid API key")
        db.add(Event(application_id=key.application_id,
                     event_type=event.event_type, source_ip=event.source_ip))
        db.commit()
    return {"message": "Event received"}
