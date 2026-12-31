from fastapi.testclient import TestClient
from main import app
from make_key import make_key

client = TestClient(app)
event = {"event_type": "login_failed", "source_ip": "10.0.0.1"}

def test_only_a_valid_key_can_send_events():
    bad = client.post("/events", json=event, headers={"X-API-Key": "wrong"})
    good = client.post("/events", json=event, headers={"X-API-Key": make_key("test-app")})
    assert bad.status_code == 401
    assert good.status_code == 201
