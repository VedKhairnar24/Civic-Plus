# Software Requirements Specification (SRS)

**Project:** CivicPulse AI  
**Version:** 1.0  
**Status:** Draft baseline for review  
**Pilot location:** TBD  
**Source basis:** Existing CivicPulse AI product specification supplied in the project documentation.

> This SRS consolidates the existing product requirements. It does not imply that the application is implemented or that municipal authorities are connected to it. Requirements remain subject to project review and approval.

## 1. Product scope and requirements

## 1.1 Product overview

**CivicPulse AI** is a web-based civic issue reporting and public grievance management platform. It allows citizens to report local civic problems, attach evidence, provide a location, and track the progress of their reports.

Administrators can review reports, manage departments and staff, and assign complaints. Authorized department staff can update progress and record resolution details. The platform also provides analytics about reported issues.

AI capabilities will be introduced after the core complaint-management workflow is working. AI suggestions will support human decision-making and will not independently verify, reject, merge, or resolve complaints.

## 1.2 Problem statement

Citizens may find it difficult to report local problems and understand what happens after submitting a complaint. Reports can be scattered across different channels, and citizens may not have a consistent way to track their status.

CivicPulse AI proposes one organized platform for submitting, reviewing, assigning, tracking, and analyzing civic issue reports.

## 1.3 Product goals

1. Make civic issue reporting straightforward.
2. Give each complaint a trackable reference.
3. Provide a clear complaint status and status history.
4. Help administrators organize complaints by category, location, and department.
5. Give authorized staff a workflow for recording progress.
6. Provide useful dashboards and basic civic issue analytics.
7. Add carefully scoped AI assistance after the MVP is stable.

## 1.4 Target users

### Citizen
- Create an account and sign in.
- Submit a civic issue report.
- Add a description, category, images, and location.
- View and track their own complaints.
- View status updates and history.
- Submit feedback for eligible resolved complaints.

### Administrator
- Review submitted complaints.
- Verify or reject complaints with a reason.
- Manage departments and staff accounts.
- Assign complaints to an appropriate department and staff member.
- Monitor complaint status and dashboard analytics.

### Department staff
- View complaints assigned to them or their authorized department.
- Review complaint details and evidence.
- Update progress using permitted status transitions.
- Add remarks and resolution evidence.

## 1.5 Initial complaint categories

- Road damage and potholes
- Garbage accumulation
- Water leakage
- Drainage and sewage problems
- Damaged streetlights
- Other public infrastructure issues

The pilot city or local area is **not yet selected**. It will remain configurable and marked as TBD in the initial documentation.

## 1.6 Core product scope: MVP

### Included
- User registration and login.
- JWT-based authentication.
- Server-side role-based access control.
- Citizen complaint submission.
- Complaint category, description, and location.
- Image upload and storage metadata.
- Complaint reference number.
- Admin complaint review.
- Department and staff management.
- Complaint assignment.
- Status tracking and status history.
- Citizen complaint dashboard.
- Admin and staff dashboards.
- Basic analytics.
- Basic in-app notifications.

### Planned after MVP
- AI-assisted complaint category prediction.
- Potential duplicate complaint detection.
- Complaint text summarization.
- More advanced geographic analytics.
- Optional image classification, subject to dataset quality and evaluation.

### Out of scope for the initial project
- Direct integration with municipal or government systems.
- Claiming that reports are officially delivered to government authorities.
- Guaranteeing that a real municipal authority will resolve reports.
- Automated dispatch of field workers.
- Live GPS tracking of staff.
- Native Android or iOS applications.
- AI automatically approving, rejecting, merging, or resolving complaints.

The initial deployment is a demonstrable complaint-management platform. Any real-world municipal integration requires authorization and a confirmed integration arrangement.

## 1.7 Complaint lifecycle

Proposed statuses:

1. **Submitted** — citizen has created the complaint.
2. **Under Review** — administrator is reviewing it.
3. **Verified** — administrator has accepted it for processing.
4. **Assigned** — it has been assigned to a department and staff member.
5. **In Progress** — authorized staff has started work.
6. **Resolved** — resolution has been recorded.
7. **Rejected** — administrator has rejected it with a reason.
8. **Reopened** — an eligible complaint has been reopened for further review.

Only authorized roles may perform specific transitions. Every transition must be validated by the backend and recorded in status history. The UI must not be trusted to enforce permissions.

## 1.8 Functional requirements

| ID | Requirement |
|---|---|
| FR-01 | The system shall allow a user to register with a unique email address. |
| FR-02 | The system shall authenticate users securely. |
| FR-03 | The system shall enforce citizen, admin, and staff permissions on the backend. |
| FR-04 | A citizen shall be able to submit a complaint with a title, description, category, and location. |
| FR-05 | A citizen shall be able to attach supporting images to a complaint. |
| FR-06 | The system shall generate a unique public complaint reference. |
| FR-07 | A citizen shall be able to view and track only their own complaints. |
| FR-08 | An administrator shall be able to review, verify, or reject complaints with a reason. |
| FR-09 | An administrator shall be able to manage departments and staff. |
| FR-10 | An administrator shall be able to assign a complaint to an authorized department and staff member. |
| FR-11 | Authorized staff shall be able to update complaint progress. |
| FR-12 | The system shall record every complaint status transition with actor, timestamp, and remarks. |
| FR-13 | The system shall provide in-app notifications for relevant events. |
| FR-14 | The system shall provide basic complaint and department analytics. |
| FR-15 | A citizen shall be able to submit feedback for an eligible resolved complaint. |
| FR-16 | The later AI phase shall store predictions and potential duplicate suggestions separately from authoritative complaint data. |

## 1.9 Non-functional requirements

- **Security:** Hash passwords using a suitable password-hashing algorithm. Validate input and enforce authorization on every protected endpoint.
- **Privacy:** Do not expose private citizen details or precise complaint information to unauthorized users.
- **Performance:** Target a 95th-percentile response time below 2 seconds for common database-backed API requests under normal test conditions, excluding external service delays and file upload time.
- **Reliability:** Persist complaint records and status history consistently.
- **Maintainability:** Use modular backend code, clear schemas, migrations, and automated tests.
- **Compatibility:** Support current versions of major desktop and mobile browsers.
- **Usability:** Provide clear forms, validation messages, and readable complaint status information.
- **Scalability:** Keep the initial system as a modular monolith while allowing future components to be separated if justified.

## 1.10 MVP acceptance criteria

The MVP is acceptable when:

1. A citizen can register and sign in.
2. A citizen can submit a complaint with valid details.
3. The system creates a unique public reference.
4. A citizen can view their own complaint and status history.
5. An administrator can review and verify or reject a complaint.
6. An administrator can assign a verified complaint to an authorized department and staff member.
7. Authorized staff can update permitted complaint statuses.
8. Unauthorized users cannot access or modify protected complaints.
9. Status changes are recorded with the actor and timestamp.
10. Basic dashboard counts are calculated from stored complaint data.
11. Invalid input produces clear validation errors.
12. Core API workflows have automated tests.

---

## 2. External interfaces

| Interface | Requirement |
|---|---|
| Web UI | React + TypeScript application for citizen, admin, and staff workflows. |
| REST API | FastAPI service under `/api/v1`. See `API.md`. |
| Database | PostgreSQL accessed through SQLAlchemy and managed with Alembic migrations. |
| Map | Leaflet with OpenStreetMap tiles; location availability and provider terms must be respected. |
| File storage | Store image files in controlled file/object storage and keep metadata in PostgreSQL. |

## 3. Constraints and assumptions

- The first release is a web application and a pilot for one selected local area; the location is TBD.
- The initial architecture is a modular monolith.
- AI features are later-phase capabilities and depend on suitable labelled data and evaluation.
- Official government/municipal integration is out of scope unless separately authorized and implemented.
- The application records and manages reports within CivicPulse AI; it cannot guarantee external authority action.
- Role and resource permissions must be enforced by the backend.

## 4. Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Pilot location and local workflow are not finalized | Medium | Keep location configurable and confirm pilot scope before location-specific implementation. |
| No verified labelled dataset for AI | High for AI claims | Treat AI as optional until data is reviewed and evaluation is completed. |
| Unauthorized access to complaint or location data | High | Enforce server-side role/resource authorization and test denied access paths. |
| External map or storage service unavailable | Medium | Handle provider failures and avoid making core complaint records depend on map availability. |
| Scope grows beyond an individual project | High | Deliver the core MVP first and defer optional integrations. |

## 5. Approval status

| Review item | Status |
|---|---|
| Product scope | Draft baseline |
| Pilot location | TBD |
| API contract | Draft; refine during implementation |
| Database schema | Draft; validate before migrations |
| Security design | Required before protected workflows are released |
| Final stakeholder approval | Not recorded |
