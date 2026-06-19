import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db

TEST_DB = "sqlite:///./test.db"
engine = create_engine(TEST_DB, connect_args={"check_same_thread": False})
TestSession = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    db = TestSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def setup_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


client = TestClient(app)


def _register_and_login(username="testuser", password="testpass123"):
    client.post("/auth/register", json={
        "username": username, "email": f"{username}@example.com", "password": password
    })
    res = client.post("/auth/login", data={"username": username, "password": password})
    return res.json()["access_token"]


def test_register():
    res = client.post("/auth/register", json={
        "username": "alice", "email": "alice@example.com", "password": "secret123"
    })
    assert res.status_code == 201
    assert res.json()["username"] == "alice"


def test_login():
    token = _register_and_login()
    assert token


def test_create_task():
    token = _register_and_login()
    res = client.post(
        "/tasks/",
        json={"title": "Buy groceries", "priority": "high"},
        headers={"Authorization": f"Bearer {token}"},
    )
    assert res.status_code == 201
    assert res.json()["title"] == "Buy groceries"


def test_list_tasks():
    token = _register_and_login()
    headers = {"Authorization": f"Bearer {token}"}
    client.post("/tasks/", json={"title": "Task A"}, headers=headers)
    client.post("/tasks/", json={"title": "Task B"}, headers=headers)
    res = client.get("/tasks/", headers=headers)
    assert res.status_code == 200
    assert len(res.json()) == 2


def test_update_task():
    token = _register_and_login()
    headers = {"Authorization": f"Bearer {token}"}
    task_id = client.post("/tasks/", json={"title": "Old title"}, headers=headers).json()["id"]
    res = client.patch(f"/tasks/{task_id}", json={"title": "New title", "is_completed": True}, headers=headers)
    assert res.status_code == 200
    assert res.json()["title"] == "New title"
    assert res.json()["is_completed"] is True


def test_delete_task():
    token = _register_and_login()
    headers = {"Authorization": f"Bearer {token}"}
    task_id = client.post("/tasks/", json={"title": "To delete"}, headers=headers).json()["id"]
    res = client.delete(f"/tasks/{task_id}", headers=headers)
    assert res.status_code == 204


def test_unauthorized_access():
    res = client.get("/tasks/")
    assert res.status_code == 401
