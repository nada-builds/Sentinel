from uuid import uuid4
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_sixth_wrong_login_is_blocked():
    data = {"email": f"{uuid4()}@example.com", "password": "wrongpass123"}
    codes = [client.post("/login", json=data).status_code for _ in range(6)]
    assert codes == [401] * 5 + [429]
