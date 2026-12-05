
import os

os.environ["DATABASE_URL"] = "sqlite:///./test_employee.db"

import pytest

from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, engine


@pytest.fixture
def client():

    Base.metadata.drop_all(bind=engine)

    with TestClient(app) as test_client:
        yield test_client

    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def employee_data():

    return {
        "name": "Test Employee",
        "email": "employee@example.com",
        "department": "IT",
        "designation": "DevOps Engineer",
        "salary": 35000,
        "phone": "9876543210"
    }


def test_home(client):

    response = client.get("/")

    assert response.status_code == 200


def test_health(client):

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_create_employee(client, employee_data):

    response = client.post(
        "/employees/",
        json=employee_data
    )

    assert response.status_code == 201

    assert response.json()["name"] == "Test Employee"


def test_get_employees(client, employee_data):

    client.post(
        "/employees/",
        json=employee_data
    )

    response = client.get("/employees/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_employee_by_id(client, employee_data):

    created = client.post(
        "/employees/",
        json=employee_data
    ).json()

    response = client.get(
        f"/employees/{created['id']}"
    )

    assert response.status_code == 200


def test_update_employee(client, employee_data):

    created = client.post(
        "/employees/",
        json=employee_data
    ).json()

    employee_data["designation"] = "Cloud Engineer"

    response = client.put(
        f"/employees/{created['id']}",
        json=employee_data
    )

    assert response.status_code == 200

    assert (
        response.json()["designation"]
        == "Cloud Engineer"
    )


def test_delete_employee(client, employee_data):

    created = client.post(
        "/employees/",
        json=employee_data
    ).json()

    response = client.delete(
        f"/employees/{created['id']}"
    )

    assert response.status_code == 200

    response = client.get(
        f"/employees/{created['id']}"
    )

    assert response.status_code == 404


def test_duplicate_email(client, employee_data):

    client.post(
        "/employees/",
        json=employee_data
    )

    response = client.post(
        "/employees/",
        json=employee_data
    )

    assert response.status_code == 409


def test_employee_not_found(client):

    response = client.get("/employees/999")

    assert response.status_code == 404
