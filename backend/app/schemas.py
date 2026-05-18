from typing import Optional
from pydantic import BaseModel, Field

class EmployeeBase(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=160)
    job_title: str = Field(..., min_length=2, max_length=120)
    department: str = Field(..., min_length=2, max_length=100)
    country: str = Field(..., min_length=2, max_length=80)
    city: Optional[str] = Field(default=None, max_length=100)
    salary: float = Field(..., gt=0)
    currency: str = Field(default="USD", min_length=3, max_length=8)
    employment_type: str = Field(default="Full-time", max_length=40)
    manager_name: Optional[str] = Field(default=None, max_length=160)
    hire_date: Optional[str] = Field(default=None, max_length=20)

class EmployeeCreate(EmployeeBase):
    employee_code: Optional[str] = Field(default=None, max_length=32)

class EmployeeUpdate(BaseModel):
    full_name: Optional[str] = Field(default=None, min_length=2, max_length=160)
    job_title: Optional[str] = Field(default=None, min_length=2, max_length=120)
    department: Optional[str] = Field(default=None, min_length=2, max_length=100)
    country: Optional[str] = Field(default=None, min_length=2, max_length=80)
    city: Optional[str] = Field(default=None, max_length=100)
    salary: Optional[float] = Field(default=None, gt=0)
    currency: Optional[str] = Field(default=None, min_length=3, max_length=8)
    employment_type: Optional[str] = Field(default=None, max_length=40)
    manager_name: Optional[str] = Field(default=None, max_length=160)
    hire_date: Optional[str] = Field(default=None, max_length=20)

class EmployeeOut(EmployeeBase):
    id: int
    employee_code: str

    class Config:
        from_attributes = True

class PaginatedEmployees(BaseModel):
    total: int
    page: int
    page_size: int
    items: list[EmployeeOut]

class CountrySalaryInsight(BaseModel):
    country: str
    employee_count: int
    min_salary: float
    max_salary: float
    average_salary: float
    total_payroll: float

class JobTitleSalaryInsight(BaseModel):
    country: str
    job_title: str
    employee_count: int
    average_salary: float
    min_salary: float
    max_salary: float

class DashboardInsight(BaseModel):
    total_employees: int
    total_payroll: float
    average_salary: float
    countries: int
    departments: int
    highest_salary_country: Optional[str]
