from uuid import uuid4
from fastapi.testclient import TestClient
from main import app
from make_admin import make_admin

def logged_in():
    client = TestClient(app)
    user = {"email": f"{uuid4()}@example.com", "password": "testpass123"}
    client.post("/register", json=user)
    client.post("/login", json=user)
    return client, user["email"]

def test_logged_out():
    assert TestClient(app).get("/dashboard").status_code == 401

def test_regular_user():
    client, _ = logged_in()
    assert client.get("/dashboard").status_code == 403

def test_admin():
    client, email = logged_in()
    make_admin(email)
    assert client.get("/dashboard").status_code == 200
