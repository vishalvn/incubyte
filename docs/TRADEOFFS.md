# Trade-off Notes

## SQLite vs PostgreSQL

SQLite was selected to reduce setup complexity for evaluators. PostgreSQL would be the natural production choice where concurrent writes, access control, migrations, and operational observability matter more.

## Simple REST vs GraphQL

REST was selected because the product has clear resource boundaries and simple query patterns. GraphQL would add unnecessary complexity for this scope.

## Server-side metrics vs frontend calculations

All compensation insights are computed in the backend. This keeps salary logic auditable, testable, and consistent across clients.

## Single-page UI vs richer HR workflow

The UI is intentionally compact. A production system would add separate pages for employee profile, salary change workflow, approval history, audit log, and exports.

## Seed data realism

The seed script creates plausible synthetic data, not market-accurate compensation benchmarking. For a production HR product, salary bands should come from approved compensation data sources.
