# Architecture Notes

## Context

The assessment asks for an end-to-end salary management tool for 10,000 employees. The primary user is an HR Manager. The system therefore prioritizes ease of use, correctness of compensation metrics, and maintainable engineering structure over unnecessary platform complexity.

## Architecture

```text
React + MUI UI
   |
   | REST JSON
   v
FastAPI application
   |
   | SQLAlchemy ORM
   v
SQLite database
```

## Core entities

The central entity is `Employee`.

Captured fields:

- Employee code
- Full name
- Job title
- Department
- Country
- City
- Salary
- Currency
- Employment type
- Manager name
- Hire date

The additional fields are useful to HR because salary interpretation is rarely meaningful without department, geography, role family, currency, and employment type context.

## Design decisions

### FastAPI

FastAPI gives strong API ergonomics, validation through Pydantic, OpenAPI documentation, and fast testability.

### SQLite

SQLite is suitable for a take-home assessment and a 10,000-row dataset. It keeps setup simple and deterministic. The repository pattern keeps the path open for PostgreSQL without changing business logic.

### Indexes

Indexes were added on fields commonly used for search and analytics:

- country
- job title
- department
- salary
- country + job title
- country + salary

These support the most important HR queries: compensation by country and compensation by role within country.

### Batch seeding

The seed script uses deterministic random generation and `bulk_save_objects` in batches. This keeps the script fast and repeatable when engineers run it regularly.

## Product choices

The UI includes:

- HR dashboard cards
- Employee table
- Add/update employee form
- Salary insights by country
- Salary insights by job title within country

Additional valuable metrics included:

- Total payroll
- Average salary
- Country count
- Department count
- Highest average salary country

## Scaling notes

For the assessment dataset of 10,000 employees, server-side pagination and indexed SQL aggregations are sufficient. For larger datasets, the next steps would be:

- PostgreSQL
- Alembic migrations
- Auth and role-based access control
- Audit log for salary changes
- Background import jobs
- Caching for dashboard aggregates
- Row-level security for regional HR teams
