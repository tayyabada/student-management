import pytest
from app import create_app

@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "t.db"))
    app.testing = True
    return app.test_client()

def test_health(client):
    assert client.get("/health").json["status"] == "ok"

def test_add_and_enroll(client):
    client.post("/students", data={"name": "Ali", "roll": "01"})
    client.post("/courses", data={"code": "CC101", "title": "Cloud"})
    client.post("/enrollments", data={"student_id": 1, "course_id": 1})
    assert b"Ali - CC101" in client.get("/").data

def test_delete(client):
    client.post("/students", data={"name": "Sara", "roll": "02"})
    client.post("/students/1/delete")
    assert b"Sara" not in client.get("/").data
