from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_negative_values_bad_request():
    r = client.post("/entries/", json={"date":"2025-04-01","delivered":-1,"returned":0,"area":"A","rate":1.8})
    assert r.status_code == 400

def test_invalid_date():
    r = client.post("/entries/", json={"date":"bad-date","delivered":1,"returned":0,"area":"A","rate":1.8})
    assert r.status_code == 400
