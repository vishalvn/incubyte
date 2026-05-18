from datetime import datetime
from sqlalchemy import Column, DateTime, Float, Index, Integer, String, UniqueConstraint
from app.database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    employee_code = Column(String(32), nullable=False, unique=True, index=True)
    full_name = Column(String(160), nullable=False, index=True)
    job_title = Column(String(120), nullable=False, index=True)
    department = Column(String(100), nullable=False, index=True)
    country = Column(String(80), nullable=False, index=True)
    city = Column(String(100), nullable=True)
    salary = Column(Float, nullable=False)
    currency = Column(String(8), nullable=False, default="USD")
    employment_type = Column(String(40), nullable=False, default="Full-time")
    manager_name = Column(String(160), nullable=True)
    hire_date = Column(String(20), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    __table_args__ = (
        Index("ix_employee_country_job", "country", "job_title"),
        Index("ix_employee_country_salary", "country", "salary"),
        UniqueConstraint("employee_code", name="uq_employee_code"),
    )
