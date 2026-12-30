import time
from sqlalchemy.orm import Session
from models import engine, Application, Event, Incident, IncidentEvent

hits = {}

def record_request(ip, now=None):
    now = now or time.time()
    recent = [t for t in hits.get(ip, []) if now - t < 60] + [now]
    hits[ip] = recent
    if len(recent) <= 100:
        return
    with Session(engine) as db:
        rule = "high_volume " + ip
        if db.query(Incident).filter_by(rule=rule, status="open").first():
            return
        demo = db.query(Application).filter_by(name="demo").first()
        if not demo:
            demo = Application(name="demo")
            db.add(demo)
            db.flush()
        event = Event(application_id=demo.id, event_type="high_volume", source_ip=ip)
        incident = Incident(application_id=demo.id, rule=rule)
        db.add_all([event, incident])
        db.flush()
        db.add(IncidentEvent(incident_id=incident.id, event_id=event.id))
        db.commit()
