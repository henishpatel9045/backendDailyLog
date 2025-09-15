import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.db import create_db_and_tables
from app.db import engine
from sqlmodel import Session

client = TestClient(app)

@pytest.fixture(autouse=True)
def setup_db():
    # create tables and use fresh db file
    create_db_and_tables()
    # Note: SQLite file persists; tests assume isolated environment
    yield

def test_create_and_get():
    payload = {
        "date": "2025-01-01",
        "delivered": 10,
        "returned": 1,
        "area": "Test",
        "rate": 1.8,
        "comment": "ok"
    }
    r = client.post("/entries/", json=payload)
    assert r.status_code == 201
    data = r.json()
    assert "id" in data
    eid = data["id"]

    r2 = client.get(f"/entries/{eid}")
    assert r2.status_code == 200
    assert r2.json()["area"] == "Test"

def test_list_and_filters():
    # create two entries
    client.post("/entries/", json={"date":"2025-01-02","delivered":5,"returned":0,"area":"A","rate":1.8})
    client.post("/entries/", json={"date":"2025-02-03","delivered":7,"returned":1,"area":"B","rate":1.8})
    r = client.get("/entries/")
    assert r.status_code == 200
    assert len(r.json()) >= 2

    r2 = client.get("/entries/?area=A")
    assert r2.status_code == 200
    assert all(x["area"]=="A" for x in r2.json())

def test_patch_put_delete():
    r = client.post("/entries/", json={"date":"2025-03-01","delivered":15,"returned":2,"area":"X","rate":1.8})
    eid = r.json()["id"]

    # patch
    rpatch = client.patch(f"/entries/{eid}", json={"returned":3})
    assert rpatch.status_code == 200
    assert rpatch.json()["returned"] == 3

    # put
    rput = client.put(f"/entries/{eid}", json={"date":"2025-03-01","delivered":20,"returned":0,"area":"X","rate":2.0})
    assert rput.status_code == 200
    assert rput.json()["delivered"] == 20
    assert rput.json()["rate"] == 2.0

    # delete
    rdel = client.delete(f"/entries/{eid}")
    assert rdel.status_code == 204
    rget = client.get(f"/entries/{eid}")
    assert rget.status_code == 404
