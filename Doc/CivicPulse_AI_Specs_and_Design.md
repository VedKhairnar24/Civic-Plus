# CivicPulse AI: Product Specifications & Technical Design

**Document version:** 1.0  
**Status:** Draft for review  
**Project type:** Final-year B.Tech CSE project  
**Development model:** Individual project  
**Application:** Web application  
**Frontend:** React + TypeScript  
**Backend:** Python + FastAPI  
**Database:** PostgreSQL  

> **Project tagline:** Report. Track. Resolve. Improve.
>
> **Companion document:** [CivicPulse_AI_AI_and_Workflow_Docs.md](./CivicPulse_AI_AI_and_Workflow_Docs.md) contains the contributor guidance, project overview, and implementation plan. This document is the reference for product scope and technical design; update both documents when an approved decision affects implementation guidance.

---

# 1. PRD.md — Product Requirements Document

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

# 2. DESIGN.md — UI/UX Design Specification

## 2.1 Design principles

- Keep the interface simple and understandable for non-technical citizens.
- Make the primary action, **Report an Issue**, easy to find.
- Use consistent status labels and colors throughout the application.
- Make forms short and divide longer forms into logical sections.
- Provide clear loading, empty, success, and error states.
- Design responsive layouts for desktop, tablet, and mobile.
- Follow accessible contrast, keyboard navigation, and form-label practices.

## 2.2 Application areas

### Public and authentication pages
- Landing page
- Register
- Login
- About the platform

### Citizen dashboard
- Overview
- Report an issue
- My complaints
- Complaint details and tracking
- Notifications
- Profile
- Feedback form

### Administrator dashboard
- Overview and analytics
- All complaints
- Complaint review
- Department management
- Staff management
- Assignments
- User management
- Reports

### Department staff dashboard
- Assigned complaints
- Complaint details
- Update progress
- Add remarks
- Record resolution details

## 2.3 Main navigation

Navigation must depend on the authenticated user's role.

| Role | Main navigation |
|---|---|
| Citizen | Dashboard, Report Issue, My Complaints, Notifications, Profile |
| Admin | Dashboard, Complaints, Departments, Staff, Users, Analytics |
| Staff | Dashboard, Assigned Complaints, Notifications, Profile |

The backend remains the source of truth for authorization. Hiding a navigation item is not a security control.

## 2.4 Key screen requirements

### Landing page
- Explain the platform's purpose.
- Show supported complaint categories.
- Provide sign-in and registration actions.
- Explain that the platform is a project/pilot unless an official partnership is established.

### Complaint submission
Fields:
- Title
- Description
- Category
- Address or location description
- Map location (optional where unavailable)
- Supporting image upload

The form must validate required fields, show upload limits, and explain location permission before requesting browser GPS access.

### Citizen complaint list
Show:
- Public reference
- Complaint title
- Category
- Submission date
- Current status
- Link to complaint details

### Complaint details
Show:
- Complaint information
- Submitted images
- Location
- Current status
- Chronological status history
- Department/assignment information where appropriate
- Feedback action when eligible

### Admin complaint review
Show:
- Complaint details and evidence
- Category and location
- Citizen-submitted information
- Review actions
- Rejection reason field
- Assignment controls

### Staff complaint workspace
Show:
- Assigned complaint details
- Current status
- Allowed next actions
- Remarks field
- Resolution notes and evidence fields

## 2.5 Status presentation

Use consistent text labels. Color must not be the only way to communicate status.

| Status | Suggested visual treatment |
|---|---|
| Submitted | Neutral blue |
| Under Review | Amber |
| Verified | Teal |
| Assigned | Purple |
| In Progress | Blue |
| Resolved | Green |
| Rejected | Red |
| Reopened | Orange |

## 2.6 Responsive behavior

- **Mobile:** Single-column layouts, compact navigation, full-width forms and action buttons.
- **Tablet:** Flexible two-column dashboard layouts where appropriate.
- **Desktop:** Sidebar navigation, wider tables, dashboard cards, and map/list layouts.

Tables should become readable cards or horizontally scrollable regions on narrow screens.

## 2.7 Reusable UI components

- App layout and role-based navigation
- Button and form-field components
- Status badge
- Complaint card
- Complaint table
- Image uploader
- Location picker/map
- Status timeline
- Confirmation dialog
- Notification item
- Dashboard statistic card
- Pagination controls
- Empty-state and error-state components

## 2.8 Accessibility and usability

- Every form field must have a visible label.
- Validation errors must identify the relevant field.
- Interactive controls must be keyboard accessible.
- Images need meaningful alternative text where appropriate.
- Use adequate text contrast.
- Do not rely on color alone to explain status.
- Confirm destructive or consequential actions.

---

# 3. ARCHITECTURE.md — System Architecture

## 3.1 Architecture style

Use a **modular monolith** for the initial project. This is simpler to build, test, deploy, and maintain as an individual developer than a microservices architecture.

The frontend and backend are separate applications. The backend owns business rules, authentication, authorization, database access, and workflow validation.

## 3.2 Technology stack

| Layer | Technology |
|---|---|
| Frontend | React + TypeScript |
| UI styling | Tailwind CSS |
| Routing | React Router |
| API communication | Fetch or Axios |
| Backend | Python + FastAPI |
| Validation | Pydantic |
| ORM | SQLAlchemy |
| Database migrations | Alembic |
| Database | PostgreSQL |
| Authentication | JWT-based access tokens |
| Password hashing | Argon2id or bcrypt via a maintained library |
| Maps | Leaflet + OpenStreetMap |
| Image storage | Local storage for development; object storage for deployment |
| AI/ML later | scikit-learn |
| Testing | Pytest, HTTPX, frontend test tooling |
| API testing | Postman or Bruno |
| Version control | Git + GitHub |
| Packaging/deployment | Docker |

Use compatible, supported dependency versions and pin them in project dependency files.

## 3.3 High-level architecture

```mermaid
flowchart TD
    C[Citizen Browser]
    A[Admin Browser]
    S[Staff Browser]

    FE[React Frontend]
    API[FastAPI Backend]

    AUTH[Authentication and RBAC]
    USER[User and Department Module]
    COMP[Complaint Module]
    ASSIGN[Assignment and Workflow Module]
    NOTIFY[Notification Module]
    ANALYTICS[Analytics Module]
    AI[AI Assistance Module - Later]

    DB[(PostgreSQL)]
    FILES[(Image/File Storage)]
    MAP[Map Tiles and Geocoding Provider]

    C --> FE
    A --> FE
    S --> FE
    FE --> API
    FE --> MAP

    API --> AUTH
    API --> USER
    API --> COMP
    API --> ASSIGN
    API --> NOTIFY
    API --> ANALYTICS
    API -. later .-> AI

    AUTH --> DB
    USER --> DB
    COMP --> DB
    ASSIGN --> DB
    NOTIFY --> DB
    ANALYTICS --> DB
    AI -. later .-> DB
    COMP --> FILES
```

## 3.4 Backend module boundaries

Suggested backend modules:

- `auth`: registration, login, token handling, current-user access.
- `users`: user profiles and account management.
- `departments`: department and staff membership management.
- `complaints`: complaint creation, retrieval, and updates.
- `assignments`: assignment and reassignment workflow.
- `tracking`: status transitions and history.
- `notifications`: in-app notifications.
- `analytics`: dashboard metrics and filters.
- `ai`: future prediction and duplicate-suggestion features.

Each module should separate API routes, schemas, business logic, and data access where useful.

## 3.5 Security architecture

- Hash passwords. Never store plaintext passwords.
- Use short-lived access tokens and a considered refresh-token strategy if refresh tokens are implemented.
- Validate JWT signatures, expiry, and relevant claims.
- Enforce role and resource-level authorization in backend dependencies/services.
- Citizens may access only their own private complaint records.
- Staff may access only complaints assigned to them or their authorized department.
- Admin actions must be restricted to authorized admin accounts.
- Validate uploaded file type, size, and content; do not trust the filename or browser-provided MIME type alone.
- Store uploads outside executable/public application paths and serve them through controlled access where needed.
- Use HTTPS in deployment.
- Keep secrets in environment variables or a secrets manager, never in Git.
- Rate-limit sensitive endpoints such as login and registration where practical.
- Record important administrative actions.

## 3.6 Complaint workflow consistency

A status update should be handled as one database transaction:

1. Authenticate the actor.
2. Confirm that the actor is authorized for the complaint.
3. Validate that the requested status transition is allowed.
4. Update the complaint's current status.
5. Insert a status-history record.
6. Create relevant notification records.
7. Commit the transaction.

If a required operation fails, the transaction should roll back so the current status and history do not disagree.

## 3.7 AI integration principles

AI is a supporting module, not the authority for complaint decisions.

Potential later features:
- Text-based category suggestion using TF-IDF and Logistic Regression as a baseline.
- Duplicate candidate detection using text similarity, category, location distance, and time window.
- Complaint summarization.

AI predictions must include useful metadata such as model version and confidence where applicable. Predictions should be reviewable. Potential duplicates must not be automatically merged. Evaluate classification using precision, recall, and F1-score on a labelled dataset before presenting performance claims.

## 3.8 Deployment approach

Initial development:
- Run React and FastAPI locally.
- Run PostgreSQL locally or in Docker.
- Use local file storage for development.
- Use `.env` files excluded from Git.

Deployment:
- Build frontend assets and deploy to a frontend hosting service.
- Deploy FastAPI to a backend hosting service or container platform.
- Use managed PostgreSQL or a secured database server.
- Configure persistent object/file storage.
- Configure HTTPS, environment variables, CORS, backups, and logging.

---

# 4. DATABASE.md — Database Design

## 4.1 Database conventions

- Database: PostgreSQL.
- Use UUID primary keys for main entities.
- Use UTC timestamps.
- Use foreign keys and database constraints.
- Add indexes for common filters and joins.
- Use migrations through Alembic.
- Store image files in file/object storage, not as large binary values in ordinary complaint rows.
- Keep complaint status history rather than only overwriting the current status.

## 4.2 MVP tables

### users

| Column | Type | Rules / purpose |
|---|---|---|
| id | UUID | Primary key |
| name | VARCHAR(120) | Required |
| email | VARCHAR(255) | Required, unique |
| password_hash | TEXT | Required |
| role | VARCHAR(20) | `citizen`, `admin`, or `staff` |
| is_active | BOOLEAN | Default true |
| created_at | TIMESTAMPTZ | Creation time |
| updated_at | TIMESTAMPTZ | Last update |

Department membership for staff must be represented consistently. For the initial design, a staff user may belong to one department through a nullable `department_id` foreign key on `users`. If staff need multiple departments later, replace this with a membership junction table.

### departments

| Column | Type | Rules / purpose |
|---|---|---|
| id | UUID | Primary key |
| name | VARCHAR(120) | Required, unique |
| description | TEXT | Optional |
| is_active | BOOLEAN | Default true |
| created_at | TIMESTAMPTZ | Creation time |

### complaints

| Column | Type | Rules / purpose |
|---|---|---|
| id | UUID | Primary key |
| public_reference | VARCHAR(30) | Required, unique, non-sequential or hard to guess |
| user_id | UUID | FK to users.id |
| title | VARCHAR(180) | Required |
| description | TEXT | Required |
| category | VARCHAR(50) | Controlled category value |
| status | VARCHAR(30) | Controlled status value |
| latitude | NUMERIC(9,6) | Nullable |
| longitude | NUMERIC(9,6) | Nullable |
| address | TEXT | Optional |
| created_at | TIMESTAMPTZ | Creation time |
| updated_at | TIMESTAMPTZ | Last update |

Latitude and longitude must be either both present or both absent. Validate coordinate ranges.

### complaint_images

| Column | Type | Rules / purpose |
|---|---|---|
| id | UUID | Primary key |
| complaint_id | UUID | FK to complaints.id |
| storage_key | TEXT | Required storage identifier |
| original_name | VARCHAR(255) | Original filename |
| content_type | VARCHAR(100) | Validated content type |
| file_size_bytes | BIGINT | Validated size |
| uploaded_by | UUID | FK to users.id |
| uploaded_at | TIMESTAMPTZ | Upload time |

### assignments

| Column | Type | Rules / purpose |
|---|---|---|
| id | UUID | Primary key |
| complaint_id | UUID | FK to complaints.id |
| department_id | UUID | FK to departments.id |
| staff_id | UUID | FK to users.id |
| assigned_by | UUID | FK to users.id |
| assigned_at | TIMESTAMPTZ | Assignment time |
| ended_at | TIMESTAMPTZ | Nullable; set when assignment ends |

Keep previous assignment rows when a complaint is reassigned. Enforce at most one active assignment per complaint, for example with a partial unique index where `ended_at IS NULL`. Validate that the staff member is active and belongs to the selected department.

### status_history

| Column | Type | Rules / purpose |
|---|---|---|
| id | UUID | Primary key |
| complaint_id | UUID | FK to complaints.id |
| old_status | VARCHAR(30) | Nullable for initial status |
| new_status | VARCHAR(30) | Required |
| changed_by | UUID | FK to users.id |
| remarks | TEXT | Optional |
| created_at | TIMESTAMPTZ | Change time |

### notifications

| Column | Type | Rules / purpose |
|---|---|---|
| id | UUID | Primary key |
| user_id | UUID | FK to users.id |
| message | TEXT | Required |
| is_read | BOOLEAN | Default false |
| created_at | TIMESTAMPTZ | Creation time |
| read_at | TIMESTAMPTZ | Nullable |

### feedback

| Column | Type | Rules / purpose |
|---|---|---|
| id | UUID | Primary key |
| complaint_id | UUID | FK to complaints.id |
| user_id | UUID | FK to users.id |
| rating | INTEGER | Check constraint: 1 to 5 |
| comments | TEXT | Optional |
| created_at | TIMESTAMPTZ | Submission time |

For the MVP, enforce one feedback record per eligible complaint and its reporting citizen. The backend must verify ownership and eligibility.

## 4.3 Later-phase tables

### ai_predictions
- `id` UUID primary key
- `complaint_id` FK
- `predicted_category`
- `confidence`
- `model_version`
- `created_at`
- Optional review outcome fields

### duplicate_links
- `id` UUID primary key
- `complaint_id` FK
- `related_complaint_id` FK
- `similarity_score`
- `review_status`
- `reviewed_by` FK, nullable
- `created_at`

Prevent self-links and duplicate unordered pairs. Store these as suggestions for human review, not automatic merges.

### audit_logs
- `id` UUID primary key
- `actor_id` FK to users.id
- `action`
- `entity_type`
- `entity_id`
- `details` JSONB
- `created_at`

Avoid storing passwords, tokens, or unnecessary sensitive data in audit details.

## 4.4 Relationships

```mermaid
erDiagram
    USERS ||--o{ COMPLAINTS : submits
    USERS ||--o{ ASSIGNMENTS : assigned_staff
    USERS ||--o{ ASSIGNMENTS : assigned_by
    USERS ||--o{ STATUS_HISTORY : changes
    USERS ||--o{ NOTIFICATIONS : receives
    USERS ||--o{ FEEDBACK : submits
    DEPARTMENTS ||--o{ ASSIGNMENTS : receives
    COMPLAINTS ||--o{ COMPLAINT_IMAGES : has
    COMPLAINTS ||--o{ ASSIGNMENTS : has
    COMPLAINTS ||--o{ STATUS_HISTORY : records
    COMPLAINTS ||--o| FEEDBACK : receives
```

## 4.5 Indexes and constraints

Recommended initial indexes:
- Unique index on `users.email`.
- Unique index on `complaints.public_reference`.
- Index on `complaints.user_id`.
- Index on `complaints.status`.
- Index on `complaints.category`.
- Index on `complaints.created_at`.
- Index on `assignments.staff_id`.
- Index on `assignments.department_id`.
- Index on `status_history.complaint_id, created_at`.
- Index on `notifications.user_id, is_read`.

Additional constraints:
- Foreign keys for all relationships.
- Valid role, category, and status values.
- Rating between 1 and 5.
- Latitude and longitude range checks.
- One active assignment per complaint.
- One feedback record per complaint, subject to eligibility.
- Ensure staff and department assignment consistency in backend logic and, where practical, database constraints.

---

# 5. API.md — API Requirements

## 5.1 API conventions

- Style: REST.
- Base path: `/api/v1`.
- Data format: JSON unless uploading files.
- Authentication: `Authorization: Bearer <access_token>`.
- Use consistent response schemas and HTTP status codes.
- Use pagination for list endpoints.
- Validate request bodies using Pydantic.
- Return errors without leaking stack traces or internal secrets.

Example success response:

```json
{
  "data": {
    "id": "uuid",
    "message": "Operation completed successfully"
  }
}
```

Example validation/error response:

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "The submitted data is invalid",
    "details": []
  }
}
```

## 5.2 Authentication and user endpoints

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| POST | `/auth/register` | Public | Register a citizen |
| POST | `/auth/login` | Public | Authenticate and issue access token |
| GET | `/users/me` | Authenticated | Get current user's profile |
| PATCH | `/users/me` | Authenticated | Update permitted profile fields |
| POST | `/auth/refresh` | If refresh tokens are implemented | Refresh an access token |
| POST | `/auth/logout` | Authenticated, if token revocation is implemented | End the refresh-token session |

Public registration must not allow a caller to choose the `admin` role. Admin and staff accounts must be created or invited through an authorized administrative process.

## 5.3 Complaint endpoints

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| POST | `/complaints` | Citizen | Create a complaint |
| GET | `/complaints/mine` | Citizen | List current citizen's complaints |
| GET | `/complaints` | Admin/staff with appropriate scope | List authorized complaints |
| GET | `/complaints/{complaint_id}` | Owner/admin/authorized staff | Get complaint details |
| PATCH | `/complaints/{complaint_id}` | Owner, for permitted fields and eligible states | Edit permitted complaint details |
| POST | `/complaints/{complaint_id}/images` | Owner, subject to policy | Upload complaint image |
| GET | `/complaints/{complaint_id}/history` | Owner/admin/authorized staff | Get status history |

Use opaque UUIDs for internal resource identifiers and a separate public reference for citizen-facing tracking. Never rely on an unguessable ID as a substitute for authorization.

## 5.4 Review and assignment endpoints

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| POST | `/complaints/{complaint_id}/verify` | Admin | Verify a complaint |
| POST | `/complaints/{complaint_id}/reject` | Admin | Reject with a reason |
| POST | `/complaints/{complaint_id}/assign` | Admin | Assign department and staff |
| POST | `/complaints/{complaint_id}/reassign` | Admin | End prior active assignment and create a new one |

## 5.5 Staff workflow endpoints

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/staff/complaints` | Staff | List complaints within staff authorization scope |
| POST | `/complaints/{complaint_id}/status` | Authorized staff/admin | Submit a permitted status transition |
| POST | `/complaints/{complaint_id}/resolution` | Authorized staff | Record resolution details and evidence |

The backend must validate every transition and assignment. A staff member must not be able to update an unrelated complaint by changing a URL identifier.

## 5.6 Department and staff endpoints

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/departments` | Authenticated or public, depending on product policy | List active departments |
| POST | `/departments` | Admin | Create department |
| PATCH | `/departments/{department_id}` | Admin | Update department |
| GET | `/departments/{department_id}/staff` | Admin/authorized staff | List department staff |
| POST | `/admin/staff` | Admin | Create or invite staff account |
| PATCH | `/admin/users/{user_id}` | Admin | Update permitted user/account fields |

## 5.7 Notifications and feedback endpoints

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/notifications` | Authenticated | List current user's notifications |
| PATCH | `/notifications/{notification_id}/read` | Notification owner | Mark notification as read |
| POST | `/complaints/{complaint_id}/feedback` | Complaint owner, eligible resolved complaint | Submit feedback |
| GET | `/complaints/{complaint_id}/feedback` | Owner/admin, according to policy | View feedback |

## 5.8 Analytics endpoints

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| GET | `/analytics/overview` | Admin | Complaint totals and status summary |
| GET | `/analytics/categories` | Admin | Complaint category distribution |
| GET | `/analytics/departments` | Admin | Department workload and outcomes |
| GET | `/analytics/trends` | Admin | Complaint trends over time |
| GET | `/analytics/areas` | Admin | Geographic distribution where location data is available |

Analytics must clearly distinguish counts from severity. Missing location data must not be treated as evidence that an area has no civic issues.

## 5.9 Future AI endpoints

These endpoints are not part of the initial MVP.

| Method | Endpoint | Access | Purpose |
|---|---|---|---|
| POST | `/ai/classify` | Authorized backend workflow/admin | Suggest a complaint category |
| POST | `/ai/duplicates/check` | Admin/system workflow | Find potential duplicate complaints |
| POST | `/ai/summarize` | Authorized user/workflow | Generate a complaint summary |

AI endpoints must return suggestions and relevant metadata. They must not silently change authoritative complaint records.

## 5.10 Common HTTP status codes

| Code | Meaning | Typical use |
|---|---|---|
| 200 | OK | Successful retrieval or update |
| 201 | Created | Resource created |
| 204 | No Content | Successful operation with no response body |
| 400 | Bad Request | Invalid workflow request |
| 401 | Unauthorized | Missing or invalid authentication |
| 403 | Forbidden | Authenticated but not permitted |
| 404 | Not Found | Resource does not exist or is not visible to caller |
| 409 | Conflict | Duplicate or conflicting state |
| 413 | Payload Too Large | Upload exceeds size limit |
| 415 | Unsupported Media Type | Unsupported upload type |
| 422 | Unprocessable Entity | Request validation failed |
| 429 | Too Many Requests | Rate limit exceeded |
| 500 | Internal Server Error | Unexpected server error |

## 5.11 Pagination and filtering

List endpoints should support consistent parameters such as:

- `page`: page number, starting at 1.
- `page_size`: number of records per page, with a server-enforced maximum.
- `status`: optional status filter.
- `category`: optional category filter.
- `department_id`: optional authorized department filter.
- `from_date` and `to_date`: optional date range.
- `search`: optional search term.

Example:

`GET /api/v1/complaints?page=1&page_size=20&status=Submitted`

Example paginated response:

```json
{
  "data": [],
  "pagination": {
    "page": 1,
    "page_size": 20,
    "total_items": 0,
    "total_pages": 0
  }
}
```

## 5.12 API behavior and security requirements

- Never accept a user ID from the client as proof of ownership. Derive the authenticated user from the validated token.
- Validate ownership and role for every complaint operation.
- Validate assignment department and staff membership.
- Validate status transitions on the server.
- Record status history in the same transaction as the status update.
- Restrict upload size and accepted image formats.
- Do not return password hashes, access tokens, or private internal fields in API responses.
- Use consistent error response structures.
- Add automated tests for both allowed and denied access paths.

---

# 6. Delivery Plan and Documentation Checklist

## 6.1 Recommended build sequence

1. Review and approve this specification.
2. Create the GitHub repository and documentation structure.
3. Confirm Python, Node.js, PostgreSQL, and Git versions.
4. Create the FastAPI backend skeleton.
5. Configure PostgreSQL, SQLAlchemy, and Alembic.
6. Implement registration, login, and role-based authorization.
7. Implement complaint creation and retrieval.
8. Implement image upload and location fields.
9. Implement review, assignment, and status history.
10. Implement the React application and role-based screens.
11. Implement notifications and basic analytics.
12. Test, document, and deploy the MVP.
13. Add AI features only after the core workflow is stable.

## 6.2 Suggested repository documentation structure

The project documentation is currently maintained in two bundles in `Doc/`: this file contains the product and technical specifications, while `CivicPulse_AI_AI_and_Workflow_Docs.md` contains contributor guidance and the implementation plan. If these sections are later split into individual repository files, preserve the decisions in these bundles and keep the extracted files consistent.

```text
CivicPulse-AI/
├── docs/
│   ├── PRD.md
│   ├── DESIGN.md
│   ├── ARCHITECTURE.md
│   ├── DATABASE.md
│   └── API.md
├── frontend/
├── backend/
├── ai/
├── assets/
├── README.md
└── .gitignore
```

## 6.3 Final review checklist

- [ ] Confirm the project title and scope.
- [ ] Confirm the initial pilot area, or leave it configurable.
- [ ] Review citizen, admin, and staff workflows.
- [ ] Review complaint statuses and allowed transitions.
- [ ] Review database relationships and constraints.
- [ ] Review API permissions and error behavior.
- [ ] Review the UI pages and responsive behavior.
- [ ] Confirm MVP versus later AI features.
- [ ] Check that the companion workflow and implementation documents match the approved scope and technical decisions.
- [ ] Create the repository and add the approved documents.

---

## 7. Important project boundaries

CivicPulse AI is initially an academic and portfolio project. Unless an official agreement or integration is obtained, it must be described as a platform that records and manages reports within the application, not as an official municipal grievance portal.

Do not claim that complaints are delivered to a government authority or resolved by a municipal department unless that has actually been implemented and authorized.

AI predictions are recommendations for human review. Do not claim model accuracy, duplicate-detection quality, or real-world impact until those have been measured using a documented evaluation process.

**End of document — CivicPulse AI Product Specifications & Technical Design v1.0**
