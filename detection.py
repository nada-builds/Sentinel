from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from models import engine, Application, Event, Incident, IncidentEvent

def record(ip, event_type, limit, name):
    with Session(engine) as db:
        demo = db.query(Application).filter_by(name="demo").first()
        if not demo:
            demo = Application(name="demo")
            db.add(demo)
            db.flush()
        db.add(Event(application_id=demo.id, event_type=event_type, source_ip=ip))
        db.flush()
        since = datetime.utcnow() - timedelta(minutes=5)
        recent = db.query(Event).filter(
            Event.event_type == event_type,
            Event.source_ip == ip,
            Event.created_at >= since).all()
        if len(recent) >= limit:
            rule = name + " " + ip
            incident = db.query(Incident).filter_by(rule=rule, status="open").first()
            if not incident:
                incident = Incident(application_id=demo.id, rule=rule)
                db.add(incident)
                db.flush()
            for event in recent:
                link = {"incident_id": incident.id, "event_id": event.id}
                if not db.query(IncidentEvent).filter_by(**link).first():
                    db.add(IncidentEvent(**link))
        db.commit()

def record_failure(ip):
    record(ip, "login_failed", 5, "brute_force")

def record_denied(ip):
    record(ip, "access_denied", 3, "access_denied")
