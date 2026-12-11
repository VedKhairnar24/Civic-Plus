# CivicPulse AI - Database Design

**Version:** 1.0  
**Status:** Draft schema baseline; validate before creating migrations

## Database design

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
