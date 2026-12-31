from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_home_works_and_old_users_route_is_gone():
    assert client.get("/").status_code == 200
    assert client.get("/users").status_code == 404
