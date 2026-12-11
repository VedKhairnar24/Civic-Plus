# CivicPulse AI - UI/UX Design Specification

**Version:** 1.0  
**Status:** Draft baseline

## UI/UX design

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
