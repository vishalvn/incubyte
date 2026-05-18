import os
import tempfile

os.environ["DATABASE_URL"] = "sqlite:///./test_salary.db"

from fastapi.testclient import TestClient
from app.database import Base, engine
from app.main import app

client = TestClient(app)


def setup_function():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)


def test_create_list_update_delete_employee():
    payload = {
        "employee_code": "EMP-T001",
        "full_name": "Ananya Rao",
        "job_title": "Software Engineer",
        "department": "Engineering",
        "country": "India",
        "city": "Hyderabad",
        "salary": 2500000,
        "currency": "INR",
    }
    created = client.post("/employees", json=payload)
    assert created.status_code == 201
    emp_id = created.json()["id"]

    listed = client.get("/employees?country=India")
    assert listed.status_code == 200
    assert listed.json()["total"] == 1

    updated = client.patch(f"/employees/{emp_id}", json={"salary": 2750000})
    assert updated.status_code == 200
    assert updated.json()["salary"] == 2750000

    deleted = client.delete(f"/employees/{emp_id}")
    assert deleted.status_code == 204
    assert client.get(f"/employees/{emp_id}").status_code == 404


def test_country_and_job_title_insights():
    employees = [
        {"employee_code": "EMP-1", "full_name": "A R", "job_title": "Engineer", "department": "Engineering", "country": "India", "salary": 100.0, "currency": "INR"},
        {"employee_code": "EMP-2", "full_name": "B R", "job_title": "Engineer", "department": "Engineering", "country": "India", "salary": 300.0, "currency": "INR"},
        {"employee_code": "EMP-3", "full_name": "C R", "job_title": "Designer", "department": "Design", "country": "India", "salary": 500.0, "currency": "INR"},
    ]
    for emp in employees:
        assert client.post("/employees", json=emp).status_code == 201

    country = client.get("/insights/country/India")
    assert country.status_code == 200
    assert country.json()["min_salary"] == 100.0
    assert country.json()["max_salary"] == 500.0
    assert country.json()["average_salary"] == 300.0

    job = client.get("/insights/country/India/job-title/Engineer")
    assert job.status_code == 200
    assert job.json()["average_salary"] == 200.0
