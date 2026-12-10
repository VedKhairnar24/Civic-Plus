# CivicPulse AI: AI & Workflow Documentation

**Document bundle:** AGENTS.md, README.md, and PROJECT_IMPLEMENTATION.md  
**Project:** CivicPulse AI  
**Full title:** An Intelligent Civic Issue Reporting and Public Grievance Management System  
**Tagline:** Report. Track. Resolve. Improve.  
**Version:** 1.0  
**Status:** Draft for review  
**Platform:** Web application  
**Frontend:** React + TypeScript  
**Backend:** Python + FastAPI  
**Database:** PostgreSQL  
**Development model:** Individual project  
**Pilot location:** To be decided (TBD)

> This file contains three separate Markdown documents. Split the sections into `AGENTS.md`, `README.md`, and `PROJECT_IMPLEMENTATION.md` in the project repository.
>
> **Companion specification:** [CivicPulse_AI_Specs_and_Design.md](./CivicPulse_AI_Specs_and_Design.md) is the reference for product scope, roles, complaint lifecycle, architecture, database design, and API requirements. This workflow bundle describes how to implement and maintain that baseline; it must not silently expand or contradict it.

---

# 6. AGENTS.md

# CivicPulse AI - Agent Instructions

## 1. Purpose

This file gives development instructions to AI coding agents and human contributors working on CivicPulse AI. It defines the project context, technical conventions, quality expectations, and boundaries that must be followed when changing the codebase.

The agent must understand the existing implementation before making changes. It must not assume that a feature, endpoint, database table, dependency, or integration exists unless it is present in the repository or explicitly approved in the project documentation.

Until the documentation is split into individual repository files, use the product and technical sections in `Doc/CivicPulse_AI_Specs_and_Design.md` together with this bundle as the project documentation source. If an implementation instruction conflicts with an approved product or technical decision, flag the conflict and resolve the documents before making a material change.

## 2. Project Overview

CivicPulse AI is a web-based civic issue reporting and grievance tracking platform.

Citizens can submit reports about local problems such as:

- Road damage and potholes
- Garbage accumulation
- Water leakage
- Drainage and sewage problems
- Damaged streetlights
- Other public infrastructure issues

Administrators can review reports, manage departments, and assign complaints to authorized staff. Staff can update the progress of complaints. Citizens can track their submitted complaints.

AI capabilities will be introduced after the core complaint workflow is working reliably.

### Product boundary

CivicPulse AI is initially an independent complaint-management prototype for a selected pilot area. Do not claim that reports are officially delivered to a municipal corporation or that government departments will resolve them. Such claims require an authorized partnership or verified integration.

## 3. Approved Technology Direction

Use the following technologies unless a documented decision changes them.

| Layer | Technology |
|---|---|
| Frontend | React + TypeScript |
| Styling | Tailwind CSS |
| Backend | Python + FastAPI |
| API style | REST |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Authentication | JWT-based authentication |
| Password security | Strong password hashing |
| Maps | Leaflet + OpenStreetMap |
| Testing | Pytest |
| API testing | Postman or Bruno |
| Version control | Git + GitHub |
| Deployment | Docker |

Use a modular monolith. Do not introduce microservices without a clear, documented reason.

## 4. Repository Structure

Follow this structure unless the repository has an approved, documented alternative:

```text
CivicPulse-AI/
├── AGENTS.md
├── README.md
├── PROJECT_IMPLEMENTATION.md
├── PRD.md
├── DESIGN.md
├── ARCHITECTURE.md
├── DATABASE.md
├── API.md
├── frontend/
│   ├── src/
│   ├── public/
│   └── package.json
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   ├── tests/
│   ├── alembic/
│   └── requirements.txt
├── ai/
│   ├── data/
│   ├── models/
│   ├── notebooks/
│   └── README.md
├── docs/
│   ├── diagrams/
│   └── screenshots/
├── assets/
├── .env.example
├── .gitignore
└── docker-compose.yml
```

Do not create every folder or placeholder file automatically if it is not needed yet. Keep the repository understandable and avoid empty or unused modules.

## 5. General Development Rules

1. Read the relevant documentation before implementing a feature.
2. Inspect the existing code and reuse established patterns.
3. Make focused changes. Avoid unrelated refactoring.
4. Keep frontend, backend, database, and AI responsibilities separate.
5. Use clear names for files, variables, functions, classes, and API routes.
6. Avoid duplicate business logic.
7. Do not hardcode secrets, credentials, tokens, or environment-specific URLs.
8. Add or update tests for changed behavior.
9. Update documentation when API contracts, schema, setup, or workflows change.
10. Explain important decisions and assumptions in the completion summary.
11. Do not claim a command, test, migration, or deployment succeeded unless it was actually run and its result was checked.
12. If a requirement is unclear or conflicts with an approved document, explain the conflict and ask before making a major design change.

## 6. Backend Conventions

- Use FastAPI for HTTP endpoints.
- Use Pydantic schemas for request validation and response serialization.
- Use SQLAlchemy for database access.
- Use Alembic for schema migrations.
- Keep route handlers thin. Put business rules in service modules.
- Use dependency injection for database sessions and authenticated-user access.
- Use consistent API prefixes: `/api/v1/`.
- Return appropriate HTTP status codes.
- Validate uploaded files, including file type and size.
- Store uploaded files outside the public application source directory.
- Use UTC for stored timestamps.
- Use UUIDs for internal entity identifiers.
- Do not expose password hashes or internal secrets in API responses.

Suggested backend separation:

- `api/`: route definitions and dependency wiring
- `core/`: configuration, security, and shared infrastructure
- `models/`: SQLAlchemy database models
- `schemas/`: Pydantic request and response schemas
- `services/`: business logic and workflow rules

## 7. Frontend Conventions

- Use React with TypeScript.
- Keep reusable UI components separate from page-level components.
- Keep API communication in a dedicated service/client layer.
- Represent loading, empty, success, and error states.
- Do not rely on frontend checks as the only access-control mechanism.
- Do not store passwords or sensitive credentials in browser storage.
- Use accessible labels, keyboard navigation, and clear validation messages.
- Keep API response types aligned with the documented backend contract.

## 8. Database Rules

- Follow `DATABASE.md` as the database design reference.
- Use migrations for schema changes.
- Add foreign keys, unique constraints, indexes, and checks where appropriate.
- Preserve complaint status history. Do not only overwrite the current status.
- Preserve assignment history when a complaint is reassigned.
- Use transactions for multi-step operations that must succeed or fail together.
- Do not delete complaint history merely to simplify a workflow.
- Keep AI predictions separate from verified complaint data.
- Treat duplicate matches as suggestions for human review, not automatic merges.

## 9. Authentication and Authorization

The application has three main roles:

- `citizen`
- `admin`
- `staff`

Authorization must be enforced on the backend for every protected operation.

Expected access boundaries:

- Citizens can access their own profile and complaints.
- Staff can access complaints assigned to them or otherwise explicitly authorized for their department.
- Admins can access administrative functions according to their permissions.
- Users must not be able to change their own role through ordinary profile endpoints.
- A staff assignment must reference an active staff account authorized for the selected department.

Never trust a user ID, role, department ID, or ownership claim supplied by the browser without verifying it server-side.

## 10. Complaint Workflow Rules

The planned complaint statuses are:

`Submitted → Under Review → Verified → Assigned → In Progress → Resolved`

Other permitted outcomes include:

- `Rejected`
- `Reopened`

Do not allow arbitrary status changes. Implement and test an explicit transition policy. Every successful transition must record:

- Complaint
- Previous status
- New status
- User who made the change
- Timestamp
- Optional remarks

Only authorized users may verify, reject, assign, update, or reopen complaints.

A complaint marked as resolved should have a resolution note. Where applicable, staff should provide resolution evidence.

## 11. AI Development Rules

AI is a later development phase, after the core workflow.

Planned AI capabilities:

1. Text-based complaint category suggestion.
2. Potential duplicate complaint detection.
3. Complaint summarization.
4. Optional image classification.

Rules:

- Start with a measurable baseline, such as TF-IDF with Logistic Regression, for text classification.
- Evaluate with suitable metrics such as precision, recall, and F1-score.
- Record model version and prediction confidence.
- Do not present model predictions as verified facts.
- Provide human review for AI suggestions.
- Never let AI automatically reject, verify, assign, or resolve a complaint.
- Do not automatically merge duplicate reports.
- Do not invent training data or claim model accuracy without evaluation.
- Keep AI code isolated from core complaint workflow logic.

## 12. Privacy and Security

- Collect only information required for the platform's purpose.
- Do not expose private citizen details in public complaint views.
- Validate and sanitize user input.
- Protect against broken object-level authorization.
- Apply upload size and content-type restrictions.
- Keep secrets in environment variables.
- Use `.env.example` with placeholder values only.
- Avoid logging passwords, tokens, or unnecessary personal information.
- Use HTTPS in deployed environments.
- Apply rate limits to sensitive endpoints when appropriate.

## 13. Testing Expectations

For each meaningful feature:

- Test expected successful behavior.
- Test invalid input.
- Test unauthenticated access.
- Test role-based access restrictions.
- Test ownership and department boundaries.
- Test relevant failure cases.
- Update API tests when contracts change.

Do not mark a feature complete merely because the UI renders. Verify the API, database behavior, permissions, and relevant tests.

## 14. Git and Change Management

Use small, meaningful commits. Suggested format:

```text
feat: add citizen registration endpoint
feat: implement complaint submission
fix: prevent citizens from viewing other users' complaints
test: add complaint authorization tests
docs: update API authentication examples
refactor: separate complaint service logic
```

Before committing:

1. Review changed files.
2. Run relevant tests and checks.
3. Check that secrets and local environment files are not staged.
4. Summarize what changed and any known limitations.

## 15. Definition of Done

A feature is complete only when:

- Its behavior matches the approved requirement.
- Input validation is implemented.
- Authentication and authorization are checked.
- Relevant tests pass.
- Error cases are handled.
- Documentation is updated where necessary.
- No unsupported claims are made about external integrations or real-world resolution.

---

# 7. README.md

# CivicPulse AI

**An Intelligent Civic Issue Reporting and Public Grievance Management System**

**Tagline:** Report. Track. Resolve. Improve.

CivicPulse AI is a web application concept designed to make local civic issue reporting and complaint tracking more organized and transparent.

Citizens can report local problems, provide descriptions and images, share a location, and track complaint progress. Administrators can review reports and assign them to departments or authorized staff. Staff can update progress and provide resolution details.

AI-assisted features are planned as a later phase to support complaint classification, duplicate detection, and summarization.

> **Project status:** Documentation and design phase. Features described here are planned unless they are explicitly marked as implemented in the repository.

## 1. Problem Statement

Citizens may encounter problems such as potholes, garbage accumulation, water leakage, drainage issues, and damaged streetlights. Reporting these issues and following up on their progress can be difficult when information is scattered across different channels.

CivicPulse AI proposes one platform to organize reports, maintain status history, support department assignment, and provide a clear tracking experience.

## 2. Objectives

- Provide a simple way to submit civic issue reports.
- Allow citizens to attach images and location details.
- Provide complaint reference numbers and status tracking.
- Help administrators review and assign complaints.
- Allow authorized staff to update complaint progress.
- Provide basic analytics about reported issues.
- Introduce AI assistance after the core workflow is stable.

## 3. Main Features

### Citizen

- Register and log in.
- Submit a civic complaint.
- Select a category.
- Add a description and images.
- Select a location on a map or provide location details.
- View and track submitted complaints.
- View complaint status history.
- Provide feedback on eligible resolved complaints.

### Administrator

- Review submitted complaints.
- Verify or reject reports with a reason.
- Manage departments and staff access.
- Assign complaints to departments and staff.
- Monitor complaint progress.
- View dashboard analytics.

### Department Staff

- View authorized assigned complaints.
- Review complaint information.
- Update progress and status.
- Add remarks and resolution details.
- Provide resolution evidence where supported.

### AI-assisted features (planned)

- Complaint category suggestions from text.
- Potential duplicate complaint suggestions.
- Complaint summarization.
- Optional image-based issue classification.

AI suggestions will support human decisions. AI will not independently verify, reject, assign, or resolve complaints.

## 4. User Roles

| Role | Main responsibility |
|---|---|
| Citizen | Submit and track own complaints |
| Admin | Review, manage, and assign complaints |
| Staff | Handle assigned complaints and update progress |

## 5. Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React + TypeScript |
| Styling | Tailwind CSS |
| Backend | Python + FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Authentication | JWT |
| Maps | Leaflet + OpenStreetMap |
| AI/ML (later) | scikit-learn |
| Testing | Pytest |
| API testing | Postman / Bruno |
| Version control | Git + GitHub |
| Deployment | Docker |

## 6. High-Level Architecture

```text
Citizen / Admin / Staff
          |
          v
   React Web Frontend
          |
       REST API
          |
          v
      FastAPI
          |
   -------------------
   |       |         |
 Auth   Services   Validation
   |       |
   |   Complaint Workflow
   |       |
   ------- |
          v
      PostgreSQL
          |
   File / Image Storage

       Later phase
          |
          v
    AI Assistance Module
```

The first version will use a modular monolith rather than microservices.

## 7. Complaint Categories

- Road damage / potholes
- Garbage accumulation
- Water leakage
- Drainage / sewage problems
- Damaged streetlights
- Other public infrastructure issues

## 8. Planned Complaint Lifecycle

```text
Submitted
    |
    v
Under Review
    |
    +------> Rejected
    |
    v
Verified
    |
    v
Assigned
    |
    v
In Progress
    |
    v
Resolved
    |
    +------> Reopened (when eligible)
```

Every status transition should be recorded with the user, timestamp, and optional remarks.

## 9. Repository Structure

```text
CivicPulse-AI/
├── AGENTS.md
├── README.md
├── PROJECT_IMPLEMENTATION.md
├── PRD.md
├── DESIGN.md
├── ARCHITECTURE.md
├── DATABASE.md
├── API.md
├── frontend/
├── backend/
├── ai/
├── docs/
├── assets/
├── .env.example
├── .gitignore
└── docker-compose.yml
```

## 10. Getting Started

### Prerequisites

Install the following tools:

- Python (version selected in the implementation setup)
- Node.js and npm
- PostgreSQL
- Git
- A code editor such as Visual Studio Code

### Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd CivicPulse-AI
```

### Backend setup

The following commands are the planned setup once the backend files have been created:

```bash
cd backend
python -m venv .venv
```

Activate the environment:

**Windows:**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

Install dependencies after `requirements.txt` is available:

```bash
pip install -r requirements.txt
```

Run the development server after the FastAPI application is implemented:

```bash
uvicorn app.main:app --reload
```

### Frontend setup

After the frontend application has been initialized:

```bash
cd frontend
npm install
npm run dev
```

> These are planned setup instructions. They will become executable after the corresponding project files and scripts are created.

## 11. Documentation

The logical documents below are currently consolidated in the two source bundles in `Doc/`: product and technical specifications are in `CivicPulse_AI_Specs_and_Design.md`, and contributor guidance, project overview, and implementation planning are in this file. The individual filenames below are the intended repository layout after those sections are split; until then, the bundles are the reference.

| File | Purpose |
|---|---|
| `PRD.md` | Product requirements and scope |
| `DESIGN.md` | UI/UX design and user flows |
| `ARCHITECTURE.md` | System architecture and technology decisions |
| `DATABASE.md` | Database schema and ER diagram |
| `API.md` | REST API contracts |
| `AGENTS.md` | AI agent and contributor instructions |
| `PROJECT_IMPLEMENTATION.md` | Development phases and completion tracking |

## 12. Project Scope and Limitations

- The first release is a pilot web application for a selected local area.
- The pilot location is not finalized yet.
- Official municipal integration is not included unless separately authorized and implemented.
- The application cannot guarantee that an external government authority will receive or resolve a report.
- Native mobile applications and live staff tracking are outside the initial scope.
- AI features will be added only after the core reporting and tracking workflow is functional.

## 13. Security Notes

- Passwords must be securely hashed.
- JWT authentication must be validated by the backend.
- Role-based access must be enforced server-side.
- Citizens must not access other citizens' private complaints.
- Staff must not access complaints outside their authorized assignments.
- Secrets must not be committed to Git.
- Uploaded files must be validated and stored safely.

## 14. Development Status

The project is currently in its documentation and design stage.

Planned milestones:

- [ ] Complete and review specifications.
- [ ] Create GitHub repository and project structure.
- [ ] Set up backend and database.
- [ ] Implement authentication and authorization.
- [ ] Implement complaint submission and tracking.
- [ ] Implement admin and staff workflows.
- [ ] Build the React frontend.
- [ ] Add map-based location selection.
- [ ] Add analytics.
- [ ] Add and evaluate AI-assisted features.
- [ ] Test, document, and deploy the application.

## 15. Responsible Use

CivicPulse AI is an independent software project. Use test data or appropriately authorized pilot data. Do not publish personal information, private complaint details, or location information without a valid purpose and suitable safeguards.

## 16. License

A license has not yet been selected. Add a license only after deciding how the source code may be used, modified, and redistributed.

---

# 8. PROJECT_IMPLEMENTATION.md

# CivicPulse AI - Project Implementation Plan

## 1. Purpose

This document defines the practical development sequence for CivicPulse AI. It converts the product and technical design into manageable implementation phases.

The project will be developed individually. The focus is to build a working, testable Python full-stack application while understanding each layer and being able to explain the design and implementation in a technical interview.

## 2. Implementation Principles

1. Complete the core application before advanced AI features.
2. Develop one small, verifiable feature at a time.
3. Build and test backend APIs before connecting complex frontend workflows.
4. Use Git commits to record meaningful milestones.
5. Keep the documentation aligned with the implementation.
6. Do not add technologies without a clear requirement.
7. Reserve time for integration, testing, bug fixing, and demonstration.

## 3. Development Phases

### Phase 0: Documentation and Project Foundation

**Goal:** Prepare a clear and consistent project baseline.

Tasks:

- [ ] Review the PRD, design, architecture, database, and API sections in `Doc/CivicPulse_AI_Specs_and_Design.md`.
- [ ] Review the agent instructions, README, and implementation plan in `Doc/CivicPulse_AI_AI_and_Workflow_Docs.md`.
- [ ] Resolve any conflicts between the two documentation bundles before implementation.
- [ ] Split the bundled sections into the intended standalone repository files when the repository structure is created.
- [ ] Confirm pilot location or keep it configurable.
- [ ] Create GitHub repository.
- [ ] Create initial folder structure.
- [ ] Add `.gitignore` and `.env.example`.
- [ ] Confirm installed tool versions.

Deliverable: documented repository with an agreed technical baseline.

### Phase 1: Development Environment and Backend Foundation

**Goal:** Run a minimal FastAPI backend connected to PostgreSQL.

Tasks:

- [ ] Create and activate Python virtual environment.
- [ ] Initialize backend dependencies.
- [ ] Create FastAPI application entry point.
- [ ] Add environment-based configuration.
- [ ] Configure PostgreSQL connection.
- [ ] Configure SQLAlchemy.
- [ ] Initialize Alembic.
- [ ] Add a health-check endpoint.
- [ ] Add basic structured error handling.
- [ ] Verify the API documentation page.

Acceptance checks:

- The FastAPI server starts.
- The health-check endpoint responds.
- The backend can connect to the configured database.
- No credentials are committed to the repository.

Deliverable: running backend foundation.

### Phase 2: Database Models and Migrations

**Goal:** Implement the approved MVP database schema.

Initial tables:

- [ ] users
- [ ] departments
- [ ] complaints
- [ ] complaint_images
- [ ] assignments
- [ ] status_history
- [ ] notifications
- [ ] feedback

Tasks:

- [ ] Create SQLAlchemy models.
- [ ] Define primary and foreign keys.
- [ ] Add unique and check constraints.
- [ ] Add useful indexes.
- [ ] Generate Alembic migration.
- [ ] Apply migration to development database.
- [ ] Verify relationships and constraints.

Acceptance checks:

- Migrations apply successfully.
- Foreign-key relationships work.
- Duplicate unique values are rejected.
- Timestamps use UTC consistently.

Deliverable: working MVP database schema.

### Phase 3: Authentication and Authorization

**Goal:** Secure the application and establish user roles.

Tasks:

- [ ] Implement user registration.
- [ ] Implement password hashing.
- [ ] Implement login.
- [ ] Issue and validate access tokens.
- [ ] Implement authenticated-user dependency.
- [ ] Implement role-based authorization.
- [ ] Implement current-user endpoint.
- [ ] Add tests for role and ownership boundaries.

Acceptance checks:

- Invalid credentials are rejected.
- Passwords are never stored in plain text.
- Protected endpoints reject unauthenticated requests.
- Users cannot change their own role through ordinary profile updates.
- Role restrictions are enforced by the backend.

Deliverable: working authentication and authorization.

### Phase 4: Complaint Management

**Goal:** Allow citizens to create and track complaints.

Tasks:

- [ ] Create complaint submission endpoint.
- [ ] Validate title, description, and category.
- [ ] Generate unique public reference.
- [ ] Save complaint location.
- [ ] Implement complaint listing with pagination.
- [ ] Implement complaint detail endpoint.
- [ ] Enforce citizen ownership.
- [ ] Implement complaint image upload.
- [ ] Validate image type and size.
- [ ] Implement complaint history retrieval.

Acceptance checks:

- A citizen can submit a valid complaint.
- Invalid complaint data is rejected.
- Citizens can view their own complaints.
- Citizens cannot access another user's private complaint.
- Uploaded files are validated and stored outside the source-code directory.

Deliverable: citizen complaint reporting and tracking APIs.

### Phase 5: Admin and Department Workflow

**Goal:** Allow administrators to review and assign complaints.

Tasks:

- [ ] Implement department listing and management.
- [ ] Implement staff-to-department authorization.
- [ ] Implement complaint review.
- [ ] Implement verification and rejection with remarks.
- [ ] Implement assignment and reassignment.
- [ ] Preserve assignment history.
- [ ] Implement allowed status transitions.
- [ ] Record each status change.
- [ ] Implement staff complaint listing.
- [ ] Implement staff progress updates.
- [ ] Implement resolution notes and evidence.

Acceptance checks:

- Only authorized administrators can verify, reject, and assign.
- Staff can access only authorized complaints.
- Invalid status transitions are rejected.
- Reassignment does not erase previous assignment records.
- Every status change is recorded.

Deliverable: working complaint administration workflow.

### Phase 6: React Frontend Foundation

**Goal:** Create the web interface and connect it to the backend.

Tasks:

- [ ] Initialize React with TypeScript.
- [ ] Configure Tailwind CSS.
- [ ] Create common layout and navigation.
- [ ] Create reusable form and feedback components.
- [ ] Create API client and typed API models.
- [ ] Implement registration and login screens.
- [ ] Implement protected routes and role-aware navigation.
- [ ] Handle loading, empty, success, and error states.

Acceptance checks:

- Frontend starts successfully.
- Authentication screens communicate with the backend.
- API errors are displayed clearly.
- Role-aware navigation is displayed correctly.
- Backend authorization remains authoritative.

Deliverable: connected frontend foundation.

### Phase 7: Citizen, Admin, and Staff Screens

**Goal:** Complete the main user journeys.

Citizen screens:

- [ ] Citizen dashboard.
- [ ] Submit complaint form.
- [ ] Complaint list.
- [ ] Complaint detail and status timeline.
- [ ] Feedback form.

Admin screens:

- [ ] Admin dashboard.
- [ ] Complaint review page.
- [ ] Department management.
- [ ] Staff management.
- [ ] Complaint assignment page.

Staff screens:

- [ ] Assigned complaint list.
- [ ] Complaint detail.
- [ ] Progress update form.
- [ ] Resolution update form.

Acceptance checks:

- Each role sees the appropriate screens.
- Core workflows can be completed through the UI.
- Unauthorized operations remain blocked by the backend.

Deliverable: complete core web application workflow.

### Phase 8: Map and Location Features

**Goal:** Make complaint location understandable and useful.

Tasks:

- [ ] Integrate Leaflet.
- [ ] Display an interactive map.
- [ ] Allow manual location selection.
- [ ] Request browser geolocation only with user permission.
- [ ] Store latitude and longitude.
- [ ] Display complaint location on detail pages.
- [ ] Add area-based filtering where supported.

Acceptance checks:

- Users can select a location manually.
- Denying GPS permission does not prevent manual reporting.
- Coordinates are validated.
- Private location information is not unnecessarily exposed.

Deliverable: map-based complaint location workflow.

### Phase 9: Notifications and Analytics

**Goal:** Improve tracking and administrative visibility.

Tasks:

- [ ] Create notification records for important events.
- [ ] Notify citizens about relevant status changes.
- [ ] Add notification listing and read state.
- [ ] Add complaint count summaries.
- [ ] Add category distribution.
- [ ] Add department workload summaries.
- [ ] Add pending and resolved counts.
- [ ] Add resolution-time metrics only when sufficient valid timestamps exist.
- [ ] Add area-level summaries where location data is reliable.

Acceptance checks:

- Notifications are linked to the correct recipient.
- Users cannot read another user's private notifications.
- Dashboard totals match database queries.
- Analytics do not imply that complaint volume alone measures severity.

Deliverable: notification and analytics modules.

### Phase 10: AI-Assisted Features

**Goal:** Add measurable AI assistance without replacing human review.

Recommended order:

**A. Text category suggestion**

- [ ] Prepare a labelled complaint-text dataset.
- [ ] Review and clean the data.
- [ ] Split training and evaluation data appropriately.
- [ ] Build a TF-IDF + Logistic Regression baseline.
- [ ] Evaluate precision, recall, and F1-score.
- [ ] Save model and preprocessing configuration.
- [ ] Expose a prediction service.
- [ ] Store model version and prediction confidence.
- [ ] Allow authorized human review.

**B. Potential duplicate detection**

- [ ] Compare complaint text.
- [ ] Compare categories.
- [ ] Compare geographic distance when coordinates are available.
- [ ] Apply a configurable time window.
- [ ] Return candidate matches with similarity information.
- [ ] Allow an administrator to review candidates.
- [ ] Keep reports separate unless a deliberate, audited action is approved.

**C. Optional future features**

- [ ] Complaint summarization.
- [ ] Image-based issue classification.
- [ ] Trend analysis from sufficiently reliable historical reports.

Acceptance checks:

- AI outputs are clearly labelled as suggestions.
- Evaluation results are measured and documented.
- Low-confidence results can be left for manual handling.
- AI cannot automatically reject, verify, assign, or resolve complaints.
- Duplicate suggestions do not automatically merge records.

Deliverable: evaluated AI assistance integrated with the core platform.

### Phase 11: Testing and Security Review

**Goal:** Verify that the application behaves correctly and protects user data.

Tasks:

- [ ] Add backend unit tests.
- [ ] Add API integration tests.
- [ ] Add frontend workflow tests where appropriate.
- [ ] Test authentication and authorization.
- [ ] Test complaint ownership boundaries.
- [ ] Test staff department boundaries.
- [ ] Test file upload restrictions.
- [ ] Test invalid status transitions.
- [ ] Test database constraints.
- [ ] Check environment variable handling.
- [ ] Review logs for accidental sensitive data.
- [ ] Fix high-priority defects.

Acceptance checks:

- Critical user journeys pass.
- Access-control tests pass.
- No known critical security issue is left unresolved.
- Test results are recorded accurately.

Deliverable: tested release candidate.

### Phase 12: Deployment and Final Demonstration

**Goal:** Prepare a reproducible deployment and project demonstration.

Tasks:

- [ ] Prepare Docker configuration.
- [ ] Configure production environment variables.
- [ ] Configure database deployment and migrations.
- [ ] Configure safe image storage.
- [ ] Deploy frontend and backend.
- [ ] Configure HTTPS and CORS appropriately.
- [ ] Verify production health checks.
- [ ] Prepare demo accounts with non-sensitive test data.
- [ ] Capture screenshots.
- [ ] Update README setup and deployment instructions.
- [ ] Prepare project presentation and demonstration script.

Acceptance checks:

- The deployed application starts successfully.
- Main user journeys work in the deployed environment.
- Secrets are not exposed in source control.
- Demo data does not contain real personal information without authorization.
- Known limitations are documented.

Deliverable: deployed and demonstrable project.

## 4. Suggested MVP Boundary

The first usable release should include:

- User registration and login.
- Citizen, admin, and staff roles.
- Complaint creation.
- Complaint category and description.
- Image upload.
- Manual location selection.
- Complaint status tracking.
- Status history.
- Department and staff assignment.
- Basic admin and staff dashboards.
- Basic automated tests.

AI, advanced analytics, external notifications, and complex geospatial search can follow after this MVP is stable.

## 5. Suggested Timeline

The following is a planning estimate, not a guaranteed deadline. Adjust it based on college work, learning time, and actual implementation progress.

| Phase | Estimated duration |
|---|---:|
| Documentation and foundation | 1 week |
| Backend and database | 2 weeks |
| Authentication and complaint APIs | 2 weeks |
| Admin and staff workflow | 1–2 weeks |
| React frontend | 2–3 weeks |
| Maps, notifications, analytics | 1–2 weeks |
| AI-assisted features | 2 weeks |
| Testing, deployment, and presentation | 2 weeks |

Keep a buffer for integration problems and project-report requirements. If time becomes limited, finish and test the MVP before attempting optional AI features.

## 6. Weekly Working Method

For each feature, follow this cycle:

1. Read the requirement.
2. Understand the expected user workflow.
3. Identify affected frontend, backend, and database parts.
4. Implement the smallest working version.
5. Test successful and failure cases.
6. Review security and permissions.
7. Update documentation.
8. Commit the completed change.
9. Record what is done and what remains.

Do not start several large features at the same time.

## 7. Feature Completion Tracker

Use this checklist as the project progresses. Check an item only after implementation and verification.

### Foundation

- [ ] Documentation reviewed and approved
- [ ] GitHub repository created
- [ ] Project structure created
- [ ] Backend environment configured
- [ ] Frontend environment configured
- [ ] PostgreSQL connection verified

### Backend

- [ ] Database models and migrations
- [ ] Registration and login
- [ ] JWT authentication
- [ ] Role-based authorization
- [ ] Complaint CRUD and listing
- [ ] Image upload
- [ ] Status history
- [ ] Department management
- [ ] Assignment and reassignment
- [ ] Staff progress updates
- [ ] Notifications
- [ ] Feedback
- [ ] Analytics endpoints

### Frontend

- [ ] Shared layout and navigation
- [ ] Authentication pages
- [ ] Citizen dashboard
- [ ] Complaint submission
- [ ] Complaint tracking
- [ ] Admin dashboard
- [ ] Department and staff screens
- [ ] Staff dashboard
- [ ] Map and location selection
- [ ] Notifications and feedback

### AI

- [ ] Labelled dataset prepared
- [ ] Text classification baseline trained
- [ ] Model evaluation documented
- [ ] Prediction API integrated
- [ ] Duplicate candidate detection
- [ ] Human review workflow
- [ ] Optional AI enhancements

### Release

- [ ] Backend tests
- [ ] Frontend workflow checks
- [ ] Authorization tests
- [ ] Security review
- [ ] Docker configuration
- [ ] Deployment verified
- [ ] README updated
- [ ] Screenshots and demo prepared
- [ ] Final project presentation prepared

## 8. Git Commit Strategy

Use clear commits after small, verified milestones.

Examples:

```text
docs: add project specifications and agent instructions
chore: initialize backend structure
chore: configure FastAPI application
feat: add PostgreSQL database connection
feat: create user registration API
feat: implement JWT authentication
feat: add complaint submission API
test: cover complaint ownership permissions
feat: add complaint status history
feat: implement department assignment
feat: build citizen complaint dashboard
feat: add map-based location selection
feat: add complaint category prediction
docs: update deployment instructions
```

Do not use a commit message that claims a feature is complete if it is only partially implemented.

## 9. Technical Demonstration Checklist

For a final project demonstration, prepare a complete scenario:

1. Register or log in as a citizen.
2. Submit a sample pothole complaint.
3. Add a description, image, and location.
4. Show the generated complaint reference.
5. Log in as an administrator.
6. Review and verify the complaint.
7. Assign it to a department and staff account.
8. Log in as the assigned staff member.
9. Update progress and add remarks.
10. Mark it resolved with a resolution note.
11. Return to the citizen account.
12. Show the updated status history.
13. Show dashboard analytics.
14. Demonstrate AI suggestions separately, if implemented and evaluated.

Use test accounts and sample data. Do not imply that the demonstration represents an official municipal workflow unless that integration has actually been authorized and verified.

## 10. Final Project Completion Criteria

CivicPulse AI can be considered ready for final demonstration when:

- The main citizen, admin, and staff workflows work end to end.
- Authentication and authorization are tested.
- Complaint and assignment histories are preserved.
- Data validation and error handling are implemented.
- The frontend and backend are integrated.
- The application is deployed or can be run reproducibly.
- Documentation reflects the actual implementation.
- AI claims are supported by evaluation, if AI features are included.
- Limitations and future improvements are clearly explained.

---

## Document Maintenance

These documents are a starting baseline. When an implementation decision changes:

1. Update the relevant document.
2. Keep the product specification and companion workflow guidance consistent; the specification remains authoritative for approved scope and technical decisions.
3. Keep API, database, architecture, README, and implementation-plan details aligned.
4. Record major decisions and reasons.
5. Update the implementation checklist to reflect verified progress.

**End of AI & Workflow Documentation Bundle.**
