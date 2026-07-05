# 🖥️ IT Helpdesk & Asset Ticketing System

A full-stack enterprise web application built with **Django** to streamline internal company IT support requests. The platform enables employees to report technical issues while empowering IT technicians to track, assign, prioritize, and resolve tickets efficiently.

---

# 📖 Table of Contents

- [Project Overview](#project-overview)
- [Purpose & Real-World Value](#purpose--real-world-value)
- [Technology Stack](#technology-stack)
- [User Roles](#user-roles)
- [System Architecture](#system-architecture)
- [Database Design](#database-design)
- [URL Routing](#url-routing)
- [Security & Access Control](#security--access-control)
- [Implementation Progress](#implementation-progress)
- [User Guide](#user-guide)

---

# 📋 Project Overview

Modern businesses rely heavily on technology. When hardware fails, software crashes, or employees lose access to company systems, productivity suffers.

This application provides a centralized IT helpdesk where employees can report issues while IT technicians manage, prioritize, and resolve requests through a structured workflow.

The system maintains a complete audit trail of every ticket from creation to resolution.

---

# 🎯 Purpose & Real-World Value

Instead of relying on scattered emails, phone calls, or instant messages, organizations can use this platform to:

- Submit IT support requests
- Track ticket progress
- Prioritize critical issues
- Assign technicians
- Maintain a history of all support requests
- Improve response times
- Reduce business downtime

---

# 💻 Technology Stack

## Backend

- Python 3
- Django
- Django ORM

## Frontend

- HTML5
- CSS3
- Django Templates (MVT)

## Database

- SQLite (Development)
- PostgreSQL (Production)

## Authentication & Security

- Django Authentication
- Django Groups & Permissions
- Role-Based Access Control (RBAC)
- Session Authentication

## Development Tools

- Git
- GitHub
- Visual Studio Code
- Virtual Environment (venv)

---

# 👥 User Roles

## 👤 Employee (Standard User)

### Goal

Report technical issues and monitor their progress.

### Capabilities

- Register and log into the system
- View a personal dashboard
- Create new support tickets
- Select:
  - Hardware
  - Software
  - Network
  - Access
- Choose urgency:
  - Low
  - Medium
  - High
  - Critical
- Add comments to existing tickets
- Track ticket status

Ticket statuses include:

- Open
- In Progress
- Resolved

---

## 🛠️ IT Technician (Staff User)

### Goal

Manage and resolve all company IT requests.

### Capabilities

- Access the staff dashboard
- View all submitted tickets
- Filter by:
  - Status
  - Category
  - Urgency
- Assign tickets
- Update ticket status
- Add internal resolution notes
- Close completed tickets

---

# 🏗️ System Architecture

The application follows Django's **Model-View-Template (MVT)** architecture.

```
Browser
   │
   ▼
HTTP Request
   │
   ▼
┌──────────────────────────────┐
│          Django              │
│                              │
│  URLs → Views → Models       │
│            │                 │
│            ▼                 │
│       Templates              │
└────────────┬─────────────────┘
             │
             ▼
      SQLite / PostgreSQL
```

---

# 🗄️ Database Design

## User Model

Uses Django's built-in authentication system.

### Responsibilities

- Authentication
- Authorization
- Sessions
- Group Permissions

Staff members are identified using Django's `is_staff` property.

---

## Ticket Model

| Field | Type | Description |
|---------|------|-------------|
| id | UUID / AutoField | Primary Key |
| title | CharField | Ticket title |
| description | TextField | Detailed issue description |
| category | ChoiceField | Hardware, Software, Network, Access |
| urgency | ChoiceField | Low, Medium, High, Critical |
| status | ChoiceField | Open, In Progress, Resolved |
| created_by | ForeignKey(User) | Employee who submitted the ticket |
| assigned_to | ForeignKey(User) | Assigned technician |
| created_at | DateTime | Creation timestamp |
| updated_at | DateTime | Last modification timestamp |

---

# 🌐 URL Routing

| URL | Access | Description |
|-----|--------|-------------|
| `/login/` | Anonymous | User login |
| `/logout/` | Authenticated | Logout |
| `/dashboard/` | Employee | Employee dashboard |
| `/ticket/new/` | Employee | Create ticket |
| `/ticket/<id>/` | Employee & Staff | View ticket |
| `/staff/queue/` | Staff Only | Master ticket queue |
| `/staff/ticket/<id>/edit/` | Staff Only | Update ticket |

---

# 🔒 Security & Access Control

## Authentication

- Django Authentication
- Session-based login
- Secure logout

## Authorization

- Role-Based Access Control (RBAC)
- Django Groups
- Staff-only views
- Ownership validation

## View Protection

Protected using:

- `@login_required`
- `@user_passes_test`
- `UserPassesTestMixin`

Employees cannot:

- View other users' tickets
- Access the IT queue
- Modify technician-only fields

---

# 🚀 Implementation Progress

## Project Setup

- [ ] Initialize Django project
- [ ] Configure applications
- [ ] Configure settings

## Authentication

- [ ] Login
- [ ] Logout
- [ ] User Roles
- [ ] Groups & Permissions

## Database

- [ ] Create Ticket model
- [ ] Run migrations

## Backend

- [ ] Views
- [ ] Forms
- [ ] Validation

## Frontend

- [ ] Dashboard
- [ ] Ticket Form
- [ ] Staff Queue
- [ ] Ticket Details

## Testing

- [ ] Authentication testing
- [ ] Role isolation
- [ ] CRUD testing

## Deployment

- [ ] Deploy application
- [ ] Record walkthrough video

---

# 📚 User Guide

*To be completed after implementation.*

The final version of this README will include:

- Installation
- Configuration
- Running locally
- Creating users
- Creating staff accounts
- Screenshots
- Deployment instructions

---

# 📄 License

This project is intended for educational and portfolio purposes.
