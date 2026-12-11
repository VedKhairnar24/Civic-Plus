# CivicPulse AI - Authentication and Security

**Version:** 1.0  
**Status:** Design baseline; implementation and threat review pending

## 1. Security objectives

- Protect citizen accounts and complaint information.
- Prevent unauthorized access across citizen, admin, and staff roles.
- Preserve the integrity of complaint status and assignment history.
- Protect uploaded images and application secrets.
- Minimize collection and exposure of personal information.

## 2. Roles and access boundaries

| Role | Permitted scope |
|---|---|
| `citizen` | Own profile and own complaints, subject to complaint state and permitted fields. |
| `admin` | Administrative workflows, complaint review, department/staff management, assignments, and analytics. |
| `staff` | Complaints assigned to them or explicitly authorized for their department. |

Enforce permissions on the backend for every protected endpoint. Hiding buttons or routes in React is not an authorization control. Do not allow users to set their own role through public registration or ordinary profile updates.

## 3. Authentication baseline

- Use JWT-based authentication as specified by the project architecture.
- Validate token signature, expiry, and required claims on every authenticated request.
- Use a maintained password-hashing library with a strong password-hashing algorithm. Argon2id is the preferred starting option; confirm library support and deployment compatibility when implementing.
- Never store plaintext passwords or return password hashes.
- Public registration creates citizen accounts only. Admin/staff accounts require an authorized administrative process.
- A refresh-token mechanism is optional and must be designed with rotation, revocation, expiry, and secure storage if introduced.
- Decide the browser token transport before frontend implementation. If using cookies, configure HttpOnly, Secure, and SameSite appropriately and add CSRF protection where needed. If using bearer tokens in memory, avoid persistent browser storage for sensitive tokens unless a documented threat assessment justifies it.

## 4. Authorization checks

For each request, the backend must establish:

1. The requester is authenticated where required.
2. The account is active.
3. The role permits the requested operation.
4. The requester is authorized for the specific resource.
5. Any department or assignment relationship is valid and current.

Never trust client-supplied `user_id`, `role`, `department_id`, or ownership claims. Derive the current user from the validated authentication context.

## 5. Complaint workflow protection

- Validate every status transition against an explicit transition policy.
- Only admins may verify or reject complaints and assign/reassign them.
- Only authorized staff/admin workflows may perform permitted progress updates.
- Citizens may view their own complaint history but cannot alter administrative status fields.
- A rejection requires a reason.
- A resolution should include a resolution note; evidence may be attached where supported.
- Update current complaint status and insert status history in the same database transaction.
- Preserve assignment history when reassigning a complaint.

## 6. API and application security

- Validate request bodies with Pydantic and apply length/range constraints.
- Use HTTPS in deployed environments.
- Configure CORS with explicit trusted origins, not a wildcard for credentialed production requests.
- Rate-limit sensitive endpoints such as login and registration where practical.
- Return consistent errors without stack traces, SQL details, tokens, or secrets.
- Use parameterized ORM/database operations.
- Keep dependencies maintained and review security advisories.
- Add security tests for authentication, role boundaries, resource ownership, and department authorization.

## 7. File upload security

- Enforce an explicit maximum file size and allowed image formats (final values to be selected during implementation).
- Do not trust file extensions or browser-supplied MIME types alone; validate file content.
- Generate storage keys rather than using user filenames as paths.
- Store files outside executable application paths and protect access to private complaint evidence.
- Keep metadata such as storage key, validated content type, file size, uploader, and timestamp in the database.
- Consider malware scanning if the deployment environment and project scope support it.

## 8. Privacy and secrets

- Collect only information needed for complaint handling.
- Do not expose private citizen details or precise complaint locations to unauthorized users.
- Do not log passwords, tokens, or unnecessary personal data.
- Keep local secrets in an ignored `.env` file and provide placeholder-only `.env.example`.
- Never commit credentials, private keys, production database URLs, or real user data.
- Define retention and deletion rules before using real pilot data.

## 9. Auditability

Record important administrative actions and complaint workflow changes. At minimum, status history should include complaint, old status, new status, actor, timestamp, and remarks. Assignment records should preserve who assigned the complaint, the target department/staff member, and when an assignment ended.

## 10. Security verification checklist

- [ ] Public registration cannot create admin/staff accounts.
- [ ] Citizen cannot access another citizen's complaint by changing an ID.
- [ ] Staff cannot access complaints outside their authorized scope.
- [ ] Inactive accounts cannot perform protected actions.
- [ ] Invalid/expired tokens are rejected.
- [ ] Invalid status transitions are rejected.
- [ ] File type and size checks are enforced server-side.
- [ ] Secrets and sensitive data are absent from logs and Git history.
- [ ] HTTPS, CORS, and production configuration are reviewed before deployment.
