import secrets, sys
from sqlalchemy.orm import Session
from models import engine, Application, ApiKey
from ingest import hash_key

def make_key(name):
    key = secrets.token_urlsafe(32)
    with Session(engine) as db:
        app = Application(name=name)
        db.add(app)
        db.flush()
        db.add(ApiKey(application_id=app.id, key_hash=hash_key(key)))
        db.commit()
    return key

if __name__ == "__main__":
    print(make_key(sys.argv[1]))
