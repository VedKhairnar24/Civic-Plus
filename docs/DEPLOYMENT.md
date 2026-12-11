# CivicPulse AI - Deployment Guide

**Version:** 1.0  
**Status:** Planned deployment baseline; hosting provider and production URLs are TBD.

## 1. Deployment scope

The planned deployment consists of:

- React frontend build hosted on a suitable static/frontend hosting service.
- FastAPI backend hosted on a suitable application/container platform.
- PostgreSQL database, preferably managed or secured on a dedicated server.
- Persistent file/object storage for complaint images.
- HTTPS, environment configuration, backups, and application logs.

No hosting provider, production URL, or municipal integration has been selected or confirmed.

## 2. Environments

| Environment | Purpose | Status |
|---|---|---|
| Development | Local feature development | Planned |
| Test/staging | Integration and release verification | To be configured |
| Production/demo | Final hosted application | Provider TBD |

Keep environment configuration separate. Never reuse development credentials in production.

## 3. Production configuration

Configure values using the hosting platform's secret/configuration facility. Likely settings include:

- Application environment and API prefix
- Database connection string
- JWT signing secret and token expiry
- Trusted CORS origins
- Frontend API base URL
- Upload storage credentials and bucket/container settings
- Logging level and service health settings

The exact variable names must match the implemented settings module. Do not commit production `.env` files or secrets.

## 4. Build and test preparation

Before deployment:

1. Install locked frontend and backend dependencies.
2. Run backend unit and integration tests.
3. Run frontend checks and build.
4. Review environment variables and CORS origins.
5. Review database migrations.
6. Confirm file storage is persistent and access-controlled.
7. Confirm no test credentials or private data are included.

Actual build/test commands must be taken from the committed package scripts and backend configuration once those files exist. Do not copy placeholder commands into a production runbook.

## 5. Database migration and backup

- Back up the database before production schema changes.
- Review Alembic migrations before applying them.
- Apply migrations as a controlled deployment step.
- Verify schema version and core read/write operations after migration.
- Define backup frequency, retention, and restore testing before real pilot data is stored.
- Do not assume a migration rollback is always safe; prefer a reviewed forward-fix for destructive changes.

## 6. Application deployment checklist

- [ ] Frontend build succeeds.
- [ ] Backend tests pass.
- [ ] Production secrets are configured outside Git.
- [ ] Database is reachable only from authorized services.
- [ ] Migrations are reviewed and applied.
- [ ] File storage persists across application restarts.
- [ ] HTTPS is enabled.
- [ ] CORS allows only intended frontend origins.
- [ ] Health endpoint and logs are available.
- [ ] Authentication and role authorization smoke tests pass.
- [ ] Citizen complaint submission and tracking smoke tests pass.
- [ ] Admin assignment and staff update smoke tests pass.
- [ ] Backup and restore procedure is documented.

## 7. Rollback and incident handling

Before each release, record the deployed commit and migration version. Define a rollback trigger such as failed health checks, critical workflow failure, data corruption, or a security issue. Revert application code only when compatible with the current database schema. For schema changes, use a reviewed recovery plan and restore from backup only after assessing data loss implications.

Record incidents, affected workflows, mitigation, and follow-up fixes. Do not expose sensitive complaint details in public incident reports.

## 8. Monitoring and maintenance

Monitor service availability, error rates, database connectivity, storage capacity, and failed background operations if any are introduced. Review dependency updates and security advisories. Keep access to production logs and backups restricted.

## 9. Deployment limitations

- The pilot location remains TBD.
- Official municipal/government integration is not included by default.
- Deployment does not imply that external authorities receive or resolve complaints.
- Production use with real personal data requires an appropriate privacy, security, retention, and operational review.
