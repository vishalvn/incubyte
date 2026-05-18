import uuid
from sqlalchemy import asc, desc, func, select
from sqlalchemy.orm import Session
from app.models import Employee
from app.schemas import EmployeeCreate, EmployeeUpdate

ALLOWED_SORT = {
    "full_name": Employee.full_name,
    "job_title": Employee.job_title,
    "country": Employee.country,
    "department": Employee.department,
    "salary": Employee.salary,
    "employee_code": Employee.employee_code,
}

def create_employee(db: Session, payload: EmployeeCreate) -> Employee:
    code = payload.employee_code or f"EMP-{uuid.uuid4().hex[:10].upper()}"
    employee = Employee(**payload.model_dump(exclude={"employee_code"}), employee_code=code)
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


def list_employees(db: Session, page: int = 1, page_size: int = 25, search: str | None = None, country: str | None = None, job_title: str | None = None, sort_by: str = "full_name", sort_dir: str = "asc"):
    stmt = select(Employee)
    count_stmt = select(func.count(Employee.id))
    filters = []
    if search:
        like = f"%{search.strip()}%"
        filters.append(Employee.full_name.ilike(like) | Employee.employee_code.ilike(like))
    if country:
        filters.append(Employee.country == country)
    if job_title:
        filters.append(Employee.job_title == job_title)
    for f in filters:
        stmt = stmt.where(f)
        count_stmt = count_stmt.where(f)
    sort_col = ALLOWED_SORT.get(sort_by, Employee.full_name)
    stmt = stmt.order_by(desc(sort_col) if sort_dir.lower() == "desc" else asc(sort_col))
    total = db.scalar(count_stmt) or 0
    items = db.scalars(stmt.offset((page - 1) * page_size).limit(page_size)).all()
    return total, items


def get_employee(db: Session, employee_id: int) -> Employee | None:
    return db.get(Employee, employee_id)


def update_employee(db: Session, employee: Employee, payload: EmployeeUpdate) -> Employee:
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(employee, key, value)
    db.commit()
    db.refresh(employee)
    return employee


def delete_employee(db: Session, employee: Employee) -> None:
    db.delete(employee)
    db.commit()
