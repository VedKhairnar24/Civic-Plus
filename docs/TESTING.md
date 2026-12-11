# CivicPulse AI - Testing Strategy

**Version:** 1.0  
**Status:** Test strategy baseline; test cases expand with implementation.

## 1. Testing objectives

- Verify requirements and complaint workflows.
- Catch invalid data and workflow errors.
- Confirm role and resource authorization.
- Protect complaint history and assignment integrity.
- Verify frontend and API behavior together.
- Confirm deployment configuration without exposing secrets.

## 2. Test levels

| Level | Scope | Suggested tools |
|---|---|---|
| Unit | Service functions, validators, transition rules, helpers | Pytest |
| API/integration | FastAPI endpoints, database operations, authorization | Pytest + HTTPX |
| Database | Constraints, migrations, transaction behavior | PostgreSQL test database + Alembic |
| Frontend | Components, forms, navigation, state handling | React testing tools selected during setup |
| End-to-end | Citizen/admin/staff user journeys | Browser automation tool selected later |
| Manual/API exploration | Request/response and edge-case checks | Postman or Bruno |

## 3. Minimum workflow test cases

### Authentication

- Valid citizen registration succeeds.
- Duplicate email is rejected.
- Invalid credentials are rejected.
- Missing, invalid, or expired token cannot access protected endpoints.
- Public registration cannot create admin or staff roles.

### Complaint submission and access

- Authenticated citizen can create a valid complaint.
- Required fields and coordinate ranges are validated.
- Public reference is unique.
- Citizen can list and view their own complaints.
- Citizen cannot access another citizen's complaint by changing an identifier.
- Unauthenticated user cannot access private complaint data.

### Review, assignment, and staff workflow

- Admin can verify or reject a complaint with required reason rules.
- Non-admin cannot verify or reject.
- Admin can assign only an active, eligible staff member to the selected department.
- Reassignment preserves previous assignment history.
- Staff can access only assigned/authorized complaints.
- Invalid status transitions are rejected.
- Successful status changes create matching history records.
- Status and history updates roll back together if a transaction fails.

### Uploads, notifications, and feedback

- Unsupported file types and oversized files are rejected.
- Uploaded files are stored using generated storage keys.
- Notification visibility is limited to its recipient.
- Feedback is accepted only from the complaint owner when the complaint is eligible.
- Rating constraints are enforced.

### AI later phase

- AI output is stored separately from authoritative complaint status/category fields.
- AI failure does not prevent core complaint workflows.
- Duplicate candidates are not automatically merged.
- Model version and evaluation metadata are recorded.
- AI cannot perform verify/reject/assign/resolve actions.

## 4. Test data

- Use synthetic accounts and complaints for development and demonstrations.
- Create separate citizen, admin, and staff test accounts.
- Use test coordinates and non-sensitive images.
- Never copy real personal complaint data into tests without authorization and safeguards.
- Reset test data predictably between integration runs.

## 5. Quality gates

Before marking a feature complete:

- [ ] Relevant unit tests pass.
- [ ] API/integration tests pass.
- [ ] Positive and negative authorization paths are tested.
- [ ] Validation and error responses are checked.
- [ ] Database migrations are reviewed and tested.
- [ ] Frontend loading/empty/error states are verified.
- [ ] No sensitive values appear in logs or test artifacts.
- [ ] Regression tests pass for affected workflows.

## 6. Test reporting

Record date, commit, environment, commands, result, failed tests, known limitations, and any skipped tests. Do not claim coverage percentages or successful test runs unless measured from actual test output.
