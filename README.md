# 🖥️ IT Helpdesk & Asset Ticketing System

A full-stack enterprise web application built with **Django** to streamline internal company IT support requests. The platform enables employees to report technical issues while empowering IT technicians to track, assign, prioritize, and resolve tickets efficiently.

---

# 📖 Table of Contents

- [Project Overview](#-project-overview)
- [Use Case](#-use-case)
- [High-Level Technical Design](#-high-level-technical-design)
- [Implementation Progress](#-implementation-progress)
- [User Guide](#-user-guide)
- [License](#-license)

---

# 📋 Project Overview

Modern businesses rely heavily on technology. When hardware fails, software crashes, or employees lose access to company systems, productivity suffers.

This application provides a centralized IT Helpdesk where employees can report issues while IT technicians manage, prioritize, assign, and resolve requests through a structured workflow.

The system maintains a complete audit trail from ticket creation through to resolution.

---

# 🎯 Use Case

## Purpose & Real-World Value

Instead of relying on emails, phone calls, or instant messaging, organizations require a centralized support platform that records every IT issue.

The system allows employees to submit support requests while enabling IT technicians to efficiently manage, prioritize, assign, and resolve tickets. This improves communication, reduces downtime, and creates an auditable history of all technical support activities.

---

## 👥 User Roles

### 👤 Employee (Standard User)

**Goal**

Report technical problems and monitor their progress.

**Capabilities**

- Register and securely log in
- View a personal dashboard
- Submit new IT support tickets
- Select categories:
  - Hardware
  - Software
  - Network
  - Access
- Set urgency:
  - Low
  - Medium
  - High
  - Critical
- Add comments to tickets they created
- Monitor ticket status (Open, In Progress, Resolved)

---

### 🛠️ IT Technician (Staff User)

**Goal**

Manage and resolve all company IT requests.

**Capabilities**

- Log into the staff dashboard
- View all submitted tickets with real-time KPI metrics
- Filter tickets by Category, Status, and Urgency
- Assign tickets to IT staff members
- Update ticket status and urgency levels
- Add internal resolution notes invisible to standard users
- Resolve and close completed tickets

---

# 🏗️ High-Level Technical Design

## Technology Stack

### Backend
- Python 3.x
- Django Framework

### Frontend
- HTML5 & CSS3
- Bootstrap 5 & Bootstrap Icons
- Django Templates

### Database
- SQLite3

### Authentication & Authorization
- Django Authentication Engine
- Django Groups & Permissions
- Role-Based Access Control (RBAC)

---

## System Architecture

The application follows Django's **Model-View-Template (MVT)** architecture.
Browser
│
▼
HTTP Request
│
▼
┌──────────────────────────────────────┐
│              Django                  │
│                                      │
│ URLs → Views → Models                │
│            │                         │
│            ▼                         │
│         Templates                    │
└───────────┬──────────────────────────┘
│
▼
SQLite
---

## Database Design

### User
Uses Django's built-in `User` model for authentication, session management, and role isolation via `is_staff` and Group memberships.

### Ticket

| Field | Type | Description |
|---|---|---|
| id | AutoField | Primary Key |
| title | CharField | Short summary of the issue |
| description | TextField | Detailed explanation |
| category | ChoiceField | Hardware, Software, Network, Access |
| urgency | ChoiceField | Low, Medium, High, Critical |
| status | ChoiceField | Open, In Progress, Resolved |
| created_by | ForeignKey(User) | Employee who submitted the ticket |
| assigned_to | ForeignKey(User) | Assigned IT Technician |
| created_at | DateTime | Date created |
| updated_at | DateTime | Last modified |

### TicketComment

| Field | Type | Description |
|---|---|---|
| id | AutoField | Primary Key |
| ticket | ForeignKey(Ticket) | Associated support ticket |
| author | ForeignKey(User) | User posting the comment |
| comment | TextField | Discussion response or internal note content |
| is_internal | BooleanField | Flag hiding comment from standard employees |
| created_at | DateTime | Timestamp of comment creation |

---

## URL Routing Strategy

| URL | Access | Description |
|---|---|---|
| `/login/` | Anonymous | User authentication page |
| `/register/` | Anonymous | New user sign-up page |
| `/logout/` | Authenticated | User logout session termination |
| `/dashboard/` | Authenticated | Dynamic role router (Staff vs Employee) |
| `/employee/dashboard/` | Employee | Personal ticket tracking portal |
| `/ticket/new/` | Employee | Ticket submission form |
| `/ticket/<id>/` | Employee & Staff | Public ticket details & activity stream |
| `/staff/queue/` | IT Technician | Master technician queue & dashboard metrics |
| `/staff/ticket/<id>/edit/` | IT Technician | Ticket resolution & assignment management |

---

## Security & Access Control

### Authentication
- Session-based user authentication.
- Automated routing based on permissions.

### Authorization & Protection
- Endpoint isolation enforced via `@login_required` and `@user_passes_test` decorators.
- Data privacy controls prevent standard employees from inspecting external ticket IDs or accessing administrative controls.

---

# 🚀 Implementation Progress

## Project Setup
- [x] Create Django project
- [x] Create application (`tickets`)
- [x] Configure global project settings

## Authentication
- [x] User registration with role selection
- [x] User login & logout architecture
- [x] Group assignment & permission routing

## Database
- [x] Create `Ticket` and `TicketComment` models
- [x] Run database migrations

## Backend
- [x] Form validation architecture
- [x] Role-protected view controllers
- [x] Queryset filtering & real-time analytics engine

## Frontend
- [x] Responsive Bootstrap 5 Base layout & Navigation
- [x] Employee Dashboard UI
- [x] IT Staff Queue UI with metric summary cards
- [x] Public ticket activity log & private internal note system

## Testing
- [x] Authentication & authorization checks
- [x] CRUD Operations
- [x] Cross-account role isolation testing

## Deployment
- [ ] Deploy application
- [ ] Record demonstration video

---

# 📚 User Guide

## System Roles & Permissions Matrix

| Feature / Action | Employee | IT Technician |
|---|:---:|:---:|
| Create Support Ticket | ✅ | ✅ |
| View Personal Submitted Tickets | ✅ | ✅ |
| Access Global Master Queue | ❌ | ✅ |
| Filter Queue by Status / Urgency / Category | ❌ | ✅ |
| Reassign Ticket Assignee | ❌ | ✅ |
| Update Ticket Status (Open / In Progress / Resolved) | ❌ | ✅ |
| Post Public Comments on Ticket Thread | ✅ | ✅ |
| Post Private Internal Notes (Staff-Only) | ❌ | ✅ |

---

## 👤 Employee Operating Manual

### Step 1: Account Registration & Login
1. Navigate to `/register/` in your web browser.
2. Complete the form fields: `Username`, `Email`, `First Name`, `Last Name`, and `Password`.
3. Select **Employee** under role options and submit.
4. If already registered, go to `/login/` to enter your credentials. Upon logging in, you will be directed to your **Employee Dashboard**.

### Step 2: Creating a Technical Support Ticket
1. From your dashboard header, click **+ Submit Ticket**.
2. Fill out the required fields:
   * **Title**: Enter a brief summary (e.g., *"Dual monitor not displaying input"*).
   * **Category**: Choose between **Hardware**, **Software**, **Network**, or **Access**.
   * **Urgency**: Select the appropriate severity level (**Low**, **Medium**, **High**, **Critical**).
   * **Description**: Provide specific details, steps to reproduce the issue, or physical asset numbers.
3. Click **Submit Ticket**. You will be returned to your dashboard where the ticket will now appear as **Open**.

### Step 3: Monitoring Ticket Progress & Public Discussion
1. On your dashboard, review the live **Status** badge on your ticket table.
2. Click **View** next to any ticket to open its detailed view.
3. Scroll to **Activity & Discussion** to view updates from IT technicians.
4. Use the **Add a Response** form at the bottom of the page to reply directly to technician questions.

---

## 🛠️ IT Technician Operating Manual

### Step 1: Accessing the Technician Queue
1. Log in at `/login/` using your technician account credentials.
2. You will be routed automatically to the **Technician Queue** (`/staff/queue/`).

### Step 2: Reading Dashboard KPIs & Filtering Issues
* **Metric Summary Cards**: View instantaneous metrics at the top of the queue detailing total system tickets, open requests, items currently in progress, and unresolved critical tickets.
* **Filter Bar**: Select desired parameters from the **Status**, **Urgency**, or **Category** dropdowns and click **Filter** to refine your view. Click **Reset** to restore the default queue listing.

### Step 3: Ticket Management & Resolution
1. Locate the ticket in the queue table and click **Manage**.
2. Use the **Ticket Control Panel** on the left column to:
   * **Reassign**: Select yourself or another technician from the **Assigned to** dropdown.
   * **Change Status**: Shift the workflow state to **In Progress** while investigating or **Resolved** once fixed.
   * **Adjust Urgency**: Elevate critical operational blockers if necessary.
3. Click **Save Ticket Changes** to update the system state.

### Step 4: Adding Public Replies vs. Internal Technician Notes
1. Navigate to the **Discussion & Notes** section on the right side of the ticket management screen.
2. **Public Communication**: Enter your text into the response box and leave the internal note checkbox blank. Click **Post Response**. The employee will see this comment on their dashboard.
3. **Internal Note**: Enter technical diagnostic details or escalation steps into the response box and check **"Mark as Internal Note (visible to technicians only)"**. Click **Post Response**.
   * *Note: Internal notes highlight in gold with a lock icon (<i class="bi bi-lock-fill"></i>) and are strictly hidden from standard employee views.*

---

# 📄 License

This project has been developed for educational and portfolio purposes.
