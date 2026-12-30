from uuid import uuid4
from sqlalchemy.orm import Session
from models import engine, Incident
from volume import record_request

def test_101st_request_creates_one_incident():
    ip = str(uuid4())
    def count():
        with Session(engine) as db:
            return db.query(Incident).filter_by(rule="high_volume " + ip).count()
    for _ in range(100):
        record_request(ip, now=1000)
    assert count() == 0
    record_request(ip, now=1000)
    record_request(ip, now=1000)
    assert count() == 1
