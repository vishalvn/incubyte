# AI Usage Notes

## How AI was used

AI was used as an engineering accelerator for:

- Breaking down the assignment into product, backend, frontend, testing, and deployment workstreams
- Producing an initial architecture and data model
- Drafting API endpoint structure
- Generating boilerplate code for FastAPI, SQLAlchemy, React, and tests
- Reviewing likely edge cases such as empty country insights and invalid salaries
- Drafting README and architecture documentation

## Human engineering decisions retained

The following decisions were made deliberately rather than accepting generated output blindly:

- Kept the architecture simple because the requirement is a minimal usable tool, not an over-engineered enterprise platform
- Used relational schema and SQL aggregations for salary insights because compensation metrics must be deterministic and auditable
- Added indexes based on expected HR query paths
- Used deterministic seed generation so repeated engineering runs remain predictable
- Added tests around employee lifecycle and insight correctness
- Avoided building analytics in the frontend to keep salary calculations centralized and consistent

## Prompts used

Representative prompts:

1. Design an end-to-end salary management tool for an HR Manager managing 10,000 employees. Include backend APIs, UI, tests, seed strategy, and deployment notes.
2. Generate a FastAPI + SQLAlchemy data model for employees with fields required for salary analytics by country and job title.
3. Write deterministic seed logic using first_names.txt and last_names.txt with batch inserts for 10,000 employees.
4. Create tests for employee CRUD and salary insight correctness.
5. Review the design for assessment-readiness, maintainability, and product framing.

## Quality controls

AI-generated code was shaped around:

- Small functions
- Explicit validation
- Deterministic tests
- Clear API contracts
- Readable documentation
- Simple deployment path
