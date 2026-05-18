from fastapi import Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import distinct, func, select
from sqlalchemy.orm import Session
from app.database import Base, engine, get_db
from app.models import Employee
from app.repository import create_employee, delete_employee, get_employee, list_employees, update_employee
from app.schemas import (
    CountrySalaryInsight,
    DashboardInsight,
    EmployeeCreate,
    EmployeeOut,
    EmployeeUpdate,
    JobTitleSalaryInsight,
    PaginatedEmployees,
)
from app.settings import settings

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Salary Management API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in settings.cors_origins.split(",")],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/employees", response_model=EmployeeOut, status_code=201)
def add_employee(payload: EmployeeCreate, db: Session = Depends(get_db)):
    return create_employee(db, payload)

@app.get("/employees", response_model=PaginatedEmployees)
def employees(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=25, ge=1, le=200),
    search: str | None = None,
    country: str | None = None,
    job_title: str | None = None,
    sort_by: str = "full_name",
    sort_dir: str = "asc",
    db: Session = Depends(get_db),
):
    total, items = list_employees(db, page, page_size, search, country, job_title, sort_by, sort_dir)
    return {"total": total, "page": page, "page_size": page_size, "items": items}

@app.get("/employees/{employee_id}", response_model=EmployeeOut)
def employee(employee_id: int, db: Session = Depends(get_db)):
    item = get_employee(db, employee_id)
    if not item:
        raise HTTPException(status_code=404, detail="Employee not found")
    return item

@app.patch("/employees/{employee_id}", response_model=EmployeeOut)
def edit_employee(employee_id: int, payload: EmployeeUpdate, db: Session = Depends(get_db)):
    item = get_employee(db, employee_id)
    if not item:
        raise HTTPException(status_code=404, detail="Employee not found")
    return update_employee(db, item, payload)

@app.delete("/employees/{employee_id}", status_code=204)
def remove_employee(employee_id: int, db: Session = Depends(get_db)):
    item = get_employee(db, employee_id)
    if not item:
        raise HTTPException(status_code=404, detail="Employee not found")
    delete_employee(db, item)
    return None

@app.get("/insights/country/{country}", response_model=CountrySalaryInsight)
def country_insights(country: str, db: Session = Depends(get_db)):
    row = db.execute(
        select(
            func.count(Employee.id),
            func.min(Employee.salary),
            func.max(Employee.salary),
            func.avg(Employee.salary),
            func.sum(Employee.salary),
        ).where(Employee.country == country)
    ).one()
    if row[0] == 0:
        raise HTTPException(status_code=404, detail="No employees found for country")
    return {
        "country": country,
        "employee_count": row[0],
        "min_salary": round(row[1], 2),
        "max_salary": round(row[2], 2),
        "average_salary": round(row[3], 2),
        "total_payroll": round(row[4], 2),
    }

@app.get("/insights/country/{country}/job-title/{job_title}", response_model=JobTitleSalaryInsight)
def job_title_insights(country: str, job_title: str, db: Session = Depends(get_db)):
    row = db.execute(
        select(func.count(Employee.id), func.avg(Employee.salary), func.min(Employee.salary), func.max(Employee.salary))
        .where(Employee.country == country, Employee.job_title == job_title)
    ).one()
    if row[0] == 0:
        raise HTTPException(status_code=404, detail="No employees found for country and job title")
    return {
        "country": country,
        "job_title": job_title,
        "employee_count": row[0],
        "average_salary": round(row[1], 2),
        "min_salary": round(row[2], 2),
        "max_salary": round(row[3], 2),
    }

@app.get("/insights/dashboard", response_model=DashboardInsight)
def dashboard(db: Session = Depends(get_db)):
    total, payroll, avg_salary = db.execute(
        select(func.count(Employee.id), func.coalesce(func.sum(Employee.salary), 0), func.coalesce(func.avg(Employee.salary), 0))
    ).one()
    countries = db.scalar(select(func.count(distinct(Employee.country)))) or 0
    departments = db.scalar(select(func.count(distinct(Employee.department)))) or 0
    top_country = db.execute(
        select(Employee.country, func.avg(Employee.salary).label("avg_salary"))
        .group_by(Employee.country)
        .order_by(func.avg(Employee.salary).desc())
        .limit(1)
    ).first()
    return {
        "total_employees": total,
        "total_payroll": round(payroll, 2),
        "average_salary": round(avg_salary, 2),
        "countries": countries,
        "departments": departments,
        "highest_salary_country": top_country[0] if top_country else None,
    }

@app.get("/lookups")
def lookups(db: Session = Depends(get_db)):
    countries = db.scalars(select(distinct(Employee.country)).order_by(Employee.country)).all()
    job_titles = db.scalars(select(distinct(Employee.job_title)).order_by(Employee.job_title)).all()
    departments = db.scalars(select(distinct(Employee.department)).order_by(Employee.department)).all()
    return {"countries": countries, "job_titles": job_titles, "departments": departments}
