from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_valid_name():
    response = client.post("/users", json={"name": "ahmed"})
    assert response.status_code == 200

def test_number_as_name():
    response = client.post("/users", json={"name": 123})
    assert response.status_code == 422