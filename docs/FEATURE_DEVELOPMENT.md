# CivicPulse AI - Feature Development Guide

**Version:** 1.0  
**Status:** Development process baseline

## 1. Purpose

Use this workflow for each feature so implementation stays aligned with the SRS, design, API, database, and security documents.

## 2. One-feature-at-a-time workflow

1. **Read the requirement:** Identify the SRS requirement and user role.
2. **Define acceptance criteria:** Write observable success and failure conditions.
3. **Check dependencies:** Identify API, database, UI, security, and external service changes.
4. **Design the change:** Update schema/API/UI documentation if contracts change.
5. **Implement backend:** Add validation, authorization, business logic, and persistence.
6. **Test backend:** Cover success, invalid input, permissions, and failure paths.
7. **Implement frontend:** Add page/components and API integration with loading, empty, success, and error states.
8. **Test the workflow:** Verify end-to-end behavior using authorized test accounts.
9. **Review:** Check security, accessibility, logs, and regressions.
10. **Document and commit:** Update relevant docs and create a focused Git commit.

Do not start the next feature until the current feature is verified.

## 3. Feature specification template

For every feature, record:

- Feature name and requirement ID
- User role(s)
- Problem and expected behavior
- Preconditions
- Main success flow
- Alternative/error flows
- API endpoints and schemas
- Database changes and migration plan
- Authorization rules
- UI screens/components
- Test cases
- Acceptance criteria
- Known limitations

## 4. Recommended MVP feature order

1. Repository and development environment.
2. FastAPI application and health endpoint.
3. PostgreSQL connection, SQLAlchemy, and Alembic.
4. User model and registration.
5. Login and authenticated current-user endpoint.
6. Server-side role and resource authorization.
7. Department and staff management basics.
8. Complaint creation and citizen complaint listing.
9. Complaint details and status history.
10. Image upload and storage metadata.
11. Admin review, verification, and rejection.
12. Assignment and reassignment.
13. Staff progress and resolution update.
14. React app shell and authentication screens.
15. Citizen complaint form/list/detail screens.
16. Admin and staff workspaces.
17. Map/location selection.
18. Notifications and basic analytics.
19. AI-assisted features after core workflow is stable.

This is a recommended sequence, not a claim that any feature already exists.

## 5. Backend implementation conventions

- Keep route handlers focused on HTTP input/output and dependency wiring.
- Use Pydantic schemas for request and response validation.
- Put business rules in service functions.
- Use SQLAlchemy for database access and Alembic for schema changes.
- Use transactions for related updates such as status plus history.
- Return appropriate HTTP status codes and consistent error structures.
- Never trust user IDs or roles supplied by the browser.

## 6. Frontend implementation conventions

- Use typed API clients and shared TypeScript response types.
- Keep reusable components separate from page-level screens.
- Handle loading, empty, success, and error states.
- Keep role-based navigation consistent with backend permissions.
- Validate forms for usability, while repeating all important validation on the backend.
- Provide accessible labels, keyboard navigation, and responsive layouts.

## 7. Completion checklist

- [ ] Requirement and acceptance criteria are clear.
- [ ] API and database contracts are documented.
- [ ] Backend validation and authorization implemented.
- [ ] Frontend states and errors handled.
- [ ] Relevant automated tests pass.
- [ ] Unauthorized access tests pass.
- [ ] Documentation updated.
- [ ] No secrets or personal test data committed.
- [ ] Manual verification recorded.
- [ ] Focused commit created.

## 8. Commit message examples

```text
feat: add citizen registration endpoint
feat: implement complaint submission
fix: enforce complaint ownership checks
 test: cover complaint status transitions
docs: update complaint API contract
refactor: move complaint rules into service layer
```
