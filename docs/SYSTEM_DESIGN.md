# CivicPulse AI - System Design

**Version:** 1.0  
**Status:** Draft baseline

## System architecture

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
