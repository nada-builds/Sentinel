from uuid import uuid4
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_register_login_and_wrong_password():
    email = f"{uuid4()}@example.com"
    good = {"email": email, "password": "testpass123"}
    bad = {"email": email, "password": "wrongpass123"}
    assert client.post("/register", json=good).status_code == 200
    assert client.post("/register", json=good).status_code == 409
    assert client.post("/login", json=good).status_code == 200
    assert client.post("/login", json=bad).status_code == 401
