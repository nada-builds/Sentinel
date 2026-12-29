from uuid import uuid4
from sqlalchemy.orm import Session
from models import engine, Incident
from detection import record_failure

def incidents(ip):
    with Session(engine) as db:
        return db.query(Incident).filter_by(rule="brute_force " + ip).count()

def test_fifth_failure_creates_one_incident():
    ip = str(uuid4())
    for _ in range(4):
        record_failure(ip)
    assert incidents(ip) == 0
    record_failure(ip)
    record_failure(ip)
    assert incidents(ip) == 1

def test_third_denial_creates_one_incident():
    from detection import record_denied
    ip = str(uuid4())
    def count():
        with Session(engine) as db:
            return db.query(Incident).filter_by(rule="access_denied " + ip).count()
    record_denied(ip)
    record_denied(ip)
    assert count() == 0
    record_denied(ip)
    record_denied(ip)
    assert count() == 1
