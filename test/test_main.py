from fastapi.testclient import TestClient
from app.main import app
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool
from app.database import Base, get_db

engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass = StaticPool
)

TestingSessionLocal = sessionmaker(
    bind= engine,
    autoflush= False,
    autocommit = False
)

def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

@pytest.fixture
def test_db():
    Base.metadata.create_all(bind= engine)

    app.dependency_overrides[get_db] = override_get_db

    yield
    
    Base.metadata.drop_all(bind= engine)

    app.dependency_overrides.clear()

        

client = TestClient(app)

def test_get_tasks_empty(test_db):

    response = client.get('/tasks/')

    assert response.status_code == 200
    assert response.json() == []

def test_create_task(test_db):

    response = client.post(
        "/tasks/",
        json={
        "title": "Learn pytest",
        "description": "Write API tests"
        }
    )

    assert response.status_code == 201
    task_id = response.json()["id"]
    assert response.json() == {
                "id" : task_id,
                "title": "Learn pytest",
                "description": "Write API tests",
                "completed": False,
                "priority": "normal",
                "due_date": None
    }

def test_create_task_without_title(test_db):

    response = client.post(
        "/tasks/",
        json={
        "description": "Write API tests"
        }
    )

    assert response.status_code == 422

def test_get_task_not_found(test_db):
    response = client.get("/tasks/999")
    assert response.status_code == 404
    assert response.json() == {"detail": "Task not found"}

def test_get_task_by_id(test_db):
    created_task = client.post(
            "/tasks/",
            json={
            "title": "Learn pytest",
            "description": "Write API tests"
            }
        )
    task_id = created_task.json()["id"]
    response = client.get(f"/tasks/{task_id}")

    assert response.status_code == 200
    assert response.json()["title"] ==  "Learn pytest"

def test_update_task(test_db):
        created_task = client.post("/tasks/", json={
                    "title": "Learn pytest",
                    "description": "Write API tests"})
        
        task_id = created_task.json()["id"]
        response = client.patch(f"/tasks/{task_id}", json={"completed": True})

        assert response.status_code == 200
        assert response.json()["completed"] is True
        assert response.json()["title"] == "Learn pytest"


def test_update_task_with_empty_body(test_db):
    created_task = client.post("/tasks/", json={
                "title": "Learn pytest",
                "description": "Write API tests"})
    
    task_id = created_task.json()["id"]
    response = client.patch(f"/tasks/{task_id}", json={})

    assert response.status_code == 200
    assert response.json()["completed"] is False
    assert response.json()["title"] == "Learn pytest"

def test_delete_task(test_db):
    created_task = client.post(
                    "/tasks/",
                    json={
                    "title": "Learn pytest",
                    "description": "Write API tests"
                    }
                )
    task_id = created_task.json()["id"]
    response = client.delete(f"/tasks/{task_id}")

    assert response.status_code == 200

    check_response = client.get(f"/tasks/{task_id}")
    assert check_response.status_code == 404

def test_priority_validation(test_db):
        response = client.post(
            "/tasks/",
                    json={
        "title": "Finish project",
        "priority": "banana"
        }
        )

        assert response.status_code == 422

def test_reset_priority_to_normal(test_db):
    created_task = client.post("/tasks/", json={
        "title": "Urgent task",
        "priority": "high"
    })

    task_id = created_task.json()["id"]

    response = client.patch(
        f"/tasks/{task_id}",
        json={"priority": None}
    )

    assert response.status_code == 200
    assert response.json()["priority"] == "normal"

def test_create_task_with_due_date(test_db):
    response = client.post("/tasks/", json={
        "title": "Finish project",
        "due_date": "2026-12-20"
    })

    assert response.status_code == 201
    assert response.json()["due_date"] == "2026-12-20"

def test_update_task_with_due_date(test_db):
     created_task = client.post("/tasks/", json={
        "title": "Finish project"
    })

     task_id = created_task.json()["id"]

     response = client.patch(f"/tasks/{task_id}", json={"due_date": "2026-12-25"})

     assert response.status_code == 200
     assert response.json()["due_date"] == "2026-12-25"

def test_update_task_with_invalid_due_date(test_db):
    created_task = client.post("/tasks/", json={
        "title": "Finish project"
    })

    task_id = created_task.json()["id"]

    response = client.patch(f"/tasks/{task_id}", json={"due_date": "2026-12-50"})

    assert response.status_code == 422

             