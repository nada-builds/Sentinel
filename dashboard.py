from html import escape
from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import HTMLResponse
from sqlalchemy.orm import Session
from models import engine, Application, ApplicationAccess, Event, Incident

router = APIRouter()

@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request):
    user_id = request.session.get("user_id")
    if not user_id:
        raise HTTPException(401, "Log in first")
    with Session(engine) as db:
        demo = db.query(Application).filter_by(name="demo").first()
        if not demo:
            demo = Application(name="demo")
            db.add(demo)
            db.flush()
        admin = db.query(ApplicationAccess).filter_by(
            user_id=user_id, application_id=demo.id, role="admin").first()
        if not admin:
            db.add(Event(application_id=demo.id, event_type="access_denied",
                         source_ip=request.client.host))
            db.commit()
            raise HTTPException(403, "Admins only")
        events = db.query(Event).filter_by(application_id=demo.id).order_by(Event.id.desc()).limit(50)
        incidents = db.query(Incident).filter_by(application_id=demo.id).order_by(Incident.id.desc())
        page = "<meta charset='utf-8'><title>SENTINEL</title><h1>Incidents</h1><ul>"
        for i in incidents:
            page += f"<li>#{i.id} {escape(i.rule)} ({escape(i.status)})</li>"
        page += "</ul><h1>Latest events</h1><ul>"
        for e in events:
            page += f"<li>{e.created_at:%Y-%m-%d %H:%M:%S} UTC, {escape(e.event_type)}, {escape(e.source_ip or '')}</li>"
        return page + "</ul>"
