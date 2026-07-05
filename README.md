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
- Select:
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
- Monitor ticket status

Ticket statuses:

- Open
- In Progress
- Resolved

---

### 🛠️ IT Technician (Staff User)

**Goal**

Manage and resolve all company IT requests.

**Capabilities**

- Log into the staff dashboard
- View all submitted tickets
- Filter tickets by:
  - Category
  - Status
  - Urgency
- Assign tickets
- Update ticket status
- Add internal resolution notes
- Close completed tickets

---

# 🏗️ High-Level Technical Design

## Technology Stack

### Backend

- Python
- Django

### Frontend

- HTML5
- CSS3
- JavaScript
- Django Templates

### Database

- SQLite

### Authentication & Authorization

- Django Authentication
- Django Groups & Permissions
- Role-Based Access Control (RBAC)

---

## System Architecture

The application follows Django's **Model-View-Template (MVT)** architecture.

```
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
│           │                          │
│           ▼                          │
│      Templates                       │
└───────────┬──────────────────────────┘
            │
            ▼
         SQLite
```

---

## Database Design

### User

The project uses Django's built-in User model.

Responsibilities:

- Authentication
- Authorization
- Session Management
- Role Identification using Groups and `is_staff`

---

### Ticket

| Field | Type | Description |
|------|------|-------------|
| id | AutoField | Primary Key |
| title | CharField | Short summary of the issue |
| description | TextField | Detailed explanation |
| category | ChoiceField | Hardware, Software, Network, Access |
| urgency | ChoiceField | Low, Medium, High, Critical |
| status | ChoiceField | Open, In Progress, Resolved |
| created_by | ForeignKey(User) | Employee who submitted the ticket |
| assigned_to | ForeignKey(User) | Assigned technician |
| created_at | DateTime | Date created |
| updated_at | DateTime | Last modified |

---

## URL Routing Strategy

| URL | Access | Description |
|-----|--------|-------------|
| `/login/` | Anonymous | User login |
| `/logout/` | Authenticated | Logout |
| `/dashboard/` | Employee | Employee dashboard |
| `/ticket/new/` | Employee | Create ticket |
| `/ticket/<id>/` | Employee & Staff | View ticket |
| `/staff/queue/` | IT Technician | View all tickets |
| `/staff/ticket/<id>/edit/` | IT Technician | Edit ticket |

---

## Security & Access Control

### Authentication

- Django Authentication
- Session-based login

### Authorization

- Django Groups
- Role-Based Access Control

### View Protection

Protected using:

- `@login_required`
- `@user_passes_test`
- `UserPassesTestMixin`

Standard employees cannot:

- View tickets belonging to other users
- Access the staff dashboard
- Edit technician-only information

---

# 🚀 Implementation Progress

## Project Setup

- [ ] Create Django project
- [ ] Create application
- [ ] Configure settings

## Authentication

- [ ] User registration
- [ ] Login
- [ ] Logout
- [ ] Groups & Permissions

## Database

- [ ] Create Ticket model
- [ ] Run migrations

## Backend

- [ ] Models
- [ ] Forms
- [ ] Views
- [ ] Validation

## Frontend

- [ ] Employee Dashboard
- [ ] Staff Dashboard
- [ ] Ticket Details
- [ ] Ticket Creation Form

## Testing

- [ ] Authentication
- [ ] Authorization
- [ ] CRUD Operations
- [ ] Role Isolation

## Deployment

- [ ] Deploy application
- [ ] Record demonstration video

---

# 📚 User Guide

*To be completed after implementation.*

The completed guide will explain how each role uses the system.

### Employee

- Register
- Log in
- Submit a ticket
- Track ticket progress
- Add comments

### IT Technician

- Log in
- View all tickets
- Assign tickets
- Update status
- Close tickets

---

# 📄 License

This project has been developed for educational and portfolio purposes.
