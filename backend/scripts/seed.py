import argparse
import random
import sys
from datetime import date, timedelta
from pathlib import Path
from sqlalchemy import delete

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.database import Base, SessionLocal, engine
from app.models import Employee

COUNTRIES = ["India", "United States", "United Kingdom", "Germany", "Singapore", "Australia", "Canada"]
CITIES = {
    "India": ["Hyderabad", "Bengaluru", "Pune", "Chennai", "Gurugram"],
    "United States": ["Austin", "Seattle", "New York", "San Jose"],
    "United Kingdom": ["London", "Manchester"],
    "Germany": ["Berlin", "Munich"],
    "Singapore": ["Singapore"],
    "Australia": ["Sydney", "Melbourne"],
    "Canada": ["Toronto", "Vancouver"],
}
JOB_TITLES = ["Software Engineer", "Senior Software Engineer", "Product Manager", "HR Business Partner", "Data Analyst", "Engineering Manager", "Finance Analyst", "Sales Manager", "UX Designer", "DevOps Engineer"]
DEPARTMENTS = ["Engineering", "Product", "HR", "Finance", "Sales", "Design", "Operations"]
EMP_TYPES = ["Full-time", "Contract", "Part-time"]
SALARY_BANDS = {
    "India": (800000, 6500000, "INR"),
    "United States": (65000, 240000, "USD"),
    "United Kingdom": (45000, 160000, "GBP"),
    "Germany": (55000, 170000, "EUR"),
    "Singapore": (70000, 210000, "SGD"),
    "Australia": (75000, 220000, "AUD"),
    "Canada": (70000, 190000, "CAD"),
}


def read_names(path: Path) -> list[str]:
    values = [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not values:
        raise ValueError(f"No names found in {path}")
    return values


def generate_employee(i: int, first_names: list[str], last_names: list[str]) -> Employee:
    country = random.choice(COUNTRIES)
    min_salary, max_salary, currency = SALARY_BANDS[country]
    first = random.choice(first_names)
    last = random.choice(last_names)
    hire_dt = date.today() - timedelta(days=random.randint(30, 3650))
    return Employee(
        employee_code=f"EMP-{i:05d}",
        full_name=f"{first} {last}",
        job_title=random.choice(JOB_TITLES),
        department=random.choice(DEPARTMENTS),
        country=country,
        city=random.choice(CITIES[country]),
        salary=float(random.randint(min_salary, max_salary)),
        currency=currency,
        employment_type=random.choices(EMP_TYPES, weights=[90, 7, 3])[0],
        manager_name=f"{random.choice(first_names)} {random.choice(last_names)}",
        hire_date=hire_dt.isoformat(),
    )


def seed(count: int, truncate: bool, batch_size: int) -> None:
    Base.metadata.create_all(bind=engine)
    base_dir = Path(__file__).resolve().parents[1] / "data"
    first_names = read_names(base_dir / "first_names.txt")
    last_names = read_names(base_dir / "last_names.txt")
    random.seed(42)

    with SessionLocal() as db:
        if truncate:
            db.execute(delete(Employee))
            db.commit()

        batch = []
        for i in range(1, count + 1):
            batch.append(generate_employee(i, first_names, last_names))
            if len(batch) >= batch_size:
                db.bulk_save_objects(batch)
                db.commit()
                batch.clear()
        if batch:
            db.bulk_save_objects(batch)
            db.commit()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Seed salary management database")
    parser.add_argument("--count", type=int, default=10000)
    parser.add_argument("--truncate", action="store_true")
    parser.add_argument("--batch-size", type=int, default=1000)
    args = parser.parse_args()
    seed(args.count, args.truncate, args.batch_size)
