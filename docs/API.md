# CivicPulse AI - API Documentation

**Version:** 1.0  
**Status:** Draft API requirements; endpoint schemas must be finalized alongside implementation

## API requirements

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
