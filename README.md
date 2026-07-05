# IT Helpdesk & Asset Ticketing System

A full-stack enterprise web application built with Django designed to streamline internal company IT requests. The platform allows employees to report technical issues while empowering the IT department to track, assign, and resolve tickets efficiently.

---

## 📋 Phase 1: Use Case Document

### 1. Purpose & Real-World Value
In any modern enterprise, technical downtime costs money. When hardware fails or software glitches occur, employees need a reliable, centralized system to report issues rather than sending unorganized emails or chat messages. 

This system provides a structured workflow to ensure that technical problems are logged, prioritized, and assigned to the correct IT personnel, minimizing business disruption and keeping a clear audit trail of resolutions.

### 2. User Roles & Functionality

The system operates with two core enterprise roles, utilizing Django's built-in authentication and group permissions.

#### 👤 Role 1: Employee (Standard User)
* **Goal:** Report technical difficulties and monitor their resolution progress.
* **Core Capabilities:**
  * Register and securely log into the system.
  * View a personal dashboard displaying their submitted tickets and their current status (*Open*, *In Progress*, *Resolved*).
  * Create a new ticket by specifying a category (Hardware, Software, Network, Access), urgency level (Low, Medium, High, Critical), title, and detailed description.
  * Add comments or updates to an existing ticket they own.

#### 🛠️ Role 2: IT Technician (Admin / Staff User)
* **Goal:** Manage the enterprise queue, troubleshoot issues, and maintain system health.
* **Core Capabilities:**
  * Log into the secure administrative staff dashboard.
  * View a master queue of all submitted tickets across the entire organization.
  * Filter and sort tickets by urgency, category, or status.
  * Assign tickets to themselves or delegate them to other technicians.
  * Update ticket statuses as work progresses.
  * Add internal resolution notes before closing a ticket.

---

## 🏗️ Phase 2: High-Level Tech Design

### 1. System Architecture (The Skeleton)
The project follows Django’s Model-View-Template (MVT) architecture pattern. The backend handles data validation, role-based access control (RBAC), and database queries, while the frontend renders responsive interfaces using semantic HTML and custom CSS.

```text
[ Browser / Client ] 
        │
        ▼ (HTTP Requests)
┌────────────────────────────────────────────────────────┐
│ Django Web Framework                                   │
│                                                        │
│  ┌──────────────┐      ┌──────────────┐                │
│  │    URLs      │ ───> │    Views     │                │
│  └──────────────┘      └──────┬───────┘                │
│                               │                        │
│                               ▼                        │
│               ┌───────────────────────────────┐        │
│               │   Role & Context Processing   │        │
│               └───────┬───────────────┬───────┘        │
│                       │               │                │
│                       ▼               ▼                │
│            ┌─────────────┐       ┌─────────────┐       │
│            │   Models    │       │  Templates  │       │
│            └──────┬──────┘       └─────────────┘       │
└───────────────────┼────────────────────────────────────┘
                    ▼
          [ Database (SQLite/PostgreSQL) ]
