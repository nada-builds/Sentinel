from datetime import datetime
from sqlalchemy import create_engine, Column, Integer, String, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.orm import declarative_base

engine = create_engine("sqlite:///sentinel.db")
Base = declarative_base()

def key(table):
    return Column(Integer, ForeignKey(table + ".id"), nullable=False)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)

class ApplicationAccess(Base):
    __tablename__ = "application_access"
    __table_args__ = (UniqueConstraint("user_id", "application_id"),)
    id = Column(Integer, primary_key=True)
    user_id = key("users")
    application_id = key("applications")
    role = Column(String, nullable=False, default="user")

class ApiKey(Base):
    __tablename__ = "api_keys"
    id = Column(Integer, primary_key=True)
    application_id = key("applications")
    key_hash = Column(String, unique=True, nullable=False)

class Event(Base):
    __tablename__ = "events"
    id = Column(Integer, primary_key=True)
    application_id = key("applications")
    event_type = Column(String, nullable=False)
    source_ip = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)

class Incident(Base):
    __tablename__ = "incidents"
    id = Column(Integer, primary_key=True)
    application_id = key("applications")
    rule = Column(String, nullable=False)
    status = Column(String, default="open")

class IncidentEvent(Base):
    __tablename__ = "incident_events"
    __table_args__ = (UniqueConstraint("incident_id", "event_id"),)
    id = Column(Integer, primary_key=True)
    incident_id = key("incidents")
    event_id = key("events")

Base.metadata.create_all(engine)
print("Tables:", list(Base.metadata.tables))
